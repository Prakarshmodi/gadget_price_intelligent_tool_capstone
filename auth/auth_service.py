import hashlib
import secrets
from datetime import datetime, timedelta
from database.db_manager import db_manager
from utils.logger import auth_logger

class AuthService:  #---> session and auth management
    
    def __init__(self):
        self.max_login_attempts = 5
        self.lockout_duration = timedelta(minutes=15)
    
    def _hash_password(self, password, salt=None):
        if salt is None:
            salt = secrets.token_hex(16)
        
        password_salt = f"{password}{salt}"
        hashed = hashlib.sha256(password_salt.encode()).hexdigest()
        return f"{salt}:{hashed}"
    
    def _verify_password(self, password, hashed_password):
        try:
            if ':' not in hashed_password:
                # Legacy hash without salt (backward compatibility)
                return hashed_password == hashlib.sha256(password.encode()).hexdigest()
            
            salt, hash_value = hashed_password.split(':', 1)
            password_salt = f"{password}{salt}"
            return hash_value == hashlib.sha256(password_salt.encode()).hexdigest()
        except Exception:
            return False
    
    def register_user(self, username, email, password):  #---> new user 
        try:
            if not self._validate_registration_data(username, email, password):
                return False, "Invalid registration data"
            
            if db_manager.check_username_exists(username):
                auth_logger.log_registration_failed(username, email, "Username already exists")
                return False, "Username already exists"
            
            if db_manager.check_email_exists(email):
                auth_logger.log_registration_failed(username, email, "Email already registered")
                return False, "Email already registered"
            
            hashed_password = self._hash_password(password)
            success, message = db_manager.create_user(username, email, hashed_password)
            
            if success:
                auth_logger.log_registration_success(username, email)
                return True, "Registration successful! You can now login."
            else:
                auth_logger.log_registration_failed(username, email, message)
                return False, message
                
        except Exception as e:
            error_msg = f"Registration failed: {str(e)}"
            auth_logger.log_error(error_msg)
            return False, "Registration failed. Please try again."
    
    def authenticate_user(self, email, password):
        try:
            if not email or not password:
                auth_logger.log_login_failed(email, "Missing credentials")
                return False, "Email and password are required"
            
            stored_password = db_manager.get_user_password_by_email(email.lower())
            username = db_manager.get_username_by_email(email.lower())
            
            if not stored_password or not username:
                auth_logger.log_login_failed(email, "Email not found")
                return False, "Invalid email or password"
            
            if not self._verify_password(password, stored_password):
                auth_logger.log_login_failed(email, "Incorrect password")
                return False, "Invalid email or password"
            
            db_manager.update_login_info(username)
            auth_logger.log_login_success(username)
            
            return True, "Login successful", username
                
        except Exception as e:
            error_msg = f"Authentication failed: {str(e)}"
            auth_logger.log_error(error_msg)
            return False, "Authentication failed. Please try again."
    
    def _validate_registration_data(self, username, email, password):
        if not username or len(username) < 3 or len(username) > 20:
            return False
        
        if not email or '@' not in email or '.' not in email:
            return False
      
        if not password or len(password) < 8:
            return False
        
        return True
    
    def get_user_data(self, username):  #---> get user data
        try:
            return db_manager.get_user_data(username)
        except Exception as e:
            auth_logger.log_error(f"Failed to get user data for '{username}': {str(e)}")
            return None
    
    def logout_user(self, username):  #----> logout user
        try:
            auth_logger.log_logout(username)
            return True, "Logged out successfully"
        except Exception as e:
            auth_logger.log_error(f"Logout error for '{username}': {str(e)}")
            return False, "Logout failed"

auth_service = AuthService()