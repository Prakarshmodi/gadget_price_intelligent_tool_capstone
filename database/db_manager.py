import pymysql
import os
from datetime import datetime
from contextlib import contextmanager
from utils.logger import system_logger

class DatabaseManager:
    
    def __init__(self):
        self.db_config = {
            'host': os.getenv('DB_HOST', 'localhost'),
            'user': os.getenv('DB_USER', 'root'), 
            'password': os.getenv('DB_PASSWORD', 'root'),
            'database': os.getenv('DB_NAME', 'capstone_db'),
            'port': int(os.getenv('DB_PORT', 3306)),
            'charset': 'utf8mb4',
            'autocommit': True
        }
        self.init_database()
    
    @contextmanager
    def get_connection(self):
        """Context manager for database connections"""
        connection = None
        try:
            connection = pymysql.connect(**self.db_config)
            yield connection
        except Exception as e:
            system_logger.error(f"Database connection error: {str(e)}")
            raise Exception(f"Database connection failed: {str(e)}")
        finally:
            if connection:
                connection.close()
    
    def init_database(self):
        """Initialize database and create required tables"""
        try:
            self.create_users_table()
            self.create_predictions_table()
            system_logger.info("Database initialized successfully")
        except Exception as e:
            system_logger.error(f"Database initialization failed: {str(e)}")
            raise
    
    def create_users_table(self):
        create_table_query = """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            password VARCHAR(64) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_login TIMESTAMP NULL,
            login_count INT DEFAULT 0,
            is_active BOOLEAN DEFAULT TRUE
        )
        """
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(create_table_query)
            conn.commit()
            system_logger.info("Users table created/verified successfully")
    
    def create_predictions_table(self):    #---> create predictions table to store prediction history

        create_table_query = """
        CREATE TABLE IF NOT EXISTS predictions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) NOT NULL,
            company VARCHAR(100),
            type_name VARCHAR(100),
            ram INT,
            weight DECIMAL(5,2),
            touchscreen BOOLEAN,
            ips BOOLEAN,
            screen_size DECIMAL(4,2),
            resolution VARCHAR(20),
            cpu VARCHAR(100),
            hdd INT,
            ssd INT,
            gpu VARCHAR(100),
            os VARCHAR(50),
            predicted_price DECIMAL(10,2),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (username) REFERENCES users(username) ON DELETE CASCADE
        )
        """
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(create_table_query)
            conn.commit()
            system_logger.info("Predictions table created/verified successfully")
    
    # User Management Methods
    def check_username_exists(self, username):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM users WHERE username = %s", (username,))
            return cursor.fetchone()[0] > 0
    
    def check_email_exists(self, email):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM users WHERE email = %s", (email.lower(),))
            return cursor.fetchone()[0] > 0
    
    def create_user(self, username, email, hashed_password):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
                    (username, email.lower(), hashed_password)
                )
                conn.commit()
                system_logger.info(f"User '{username}' created successfully")
                return True, "User created successfully"
        except Exception as e:
            system_logger.error(f"Failed to create user '{username}': {str(e)}")
            return False, f"Failed to create user: {str(e)}"
    
    def get_user_password_by_email(self, email):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT password FROM users WHERE email = %s AND is_active = TRUE", (email,))
            result = cursor.fetchone()
            return result[0] if result else None

    def get_username_by_email(self, email):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT username FROM users WHERE email = %s AND is_active = TRUE", (email,))
            result = cursor.fetchone()
            return result[0] if result else None
    
    def update_login_info(self, username):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "UPDATE users SET last_login = %s, login_count = login_count + 1 WHERE username = %s",
                    (datetime.now(), username)
                )
                conn.commit()
                return True
        except Exception as e:
            system_logger.error(f"Error updating login info for '{username}': {str(e)}")
            return False
    
    def get_user_data(self, username):
        with self.get_connection() as conn:
            cursor = conn.cursor(pymysql.cursors.DictCursor)
            cursor.execute("SELECT * FROM users WHERE username = %s AND is_active = TRUE", (username,))
            return cursor.fetchone()
    
    # Prediction Management Methods -- Save prediction to database
    def save_prediction(self, username, prediction_data, predicted_price):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO predictions (
                        username, company, type_name, ram, weight, touchscreen, ips, 
                        screen_size, resolution, cpu, hdd, ssd, gpu, os, predicted_price
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    username, prediction_data['company'], prediction_data['type'],
                    prediction_data['ram'], prediction_data['weight'], prediction_data['touchscreen'],
                    prediction_data['ips'], prediction_data['screen_size'], prediction_data['resolution'],
                    prediction_data['cpu'], prediction_data['hdd'], prediction_data['ssd'],
                    prediction_data['gpu'], prediction_data['os'], predicted_price
                ))
                conn.commit()
                system_logger.info(f"Prediction saved for user '{username}'")
                return True
        except Exception as e:
            system_logger.error(f"Failed to save prediction for '{username}': {str(e)}")
            return False
    
    def get_user_predictions(self, username, limit=10):
        with self.get_connection() as conn:
            cursor = conn.cursor(pymysql.cursors.DictCursor)
            cursor.execute("""
                SELECT * FROM predictions 
                WHERE username = %s 
                ORDER BY created_at DESC 
                LIMIT %s
            """, (username, limit))
            return cursor.fetchall()
    
    def test_connection(self):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT 1")
                return True, "Database connection successful"
        except Exception as e:
            return False, f"Database connection failed: {str(e)}"

# Global database manager instance
db_manager = DatabaseManager()