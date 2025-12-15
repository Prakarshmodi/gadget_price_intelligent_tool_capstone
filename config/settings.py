import os
from pathlib import Path

class Settings:
    """Application settings and configuration"""
    
    # Application Info
    APP_NAME = "Gadgets Price Intelligence Tool"
    APP_VERSION = "1.0.0"
    # APP_DESCRIPTION = "ML-powered gadgets price intelligence system"
    
    # Database Configuration
    DB_CONFIG = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'user': os.getenv('DB_USER', 'root'),
        'password': os.getenv('DB_PASSWORD', 'root'),
        'database': os.getenv('DB_NAME', 'laptop_price_db'),
        'port': int(os.getenv('DB_PORT', 3306)),
        'charset': 'utf8mb4',
        'autocommit': True
    }
    
    # Security Settings
    SECURITY = {
        'password_min_length': 8,
        'max_login_attempts': 5,
        'session_timeout': 3600,  # 1 hour in seconds
        'salt_length': 16,
        'hash_algorithm': 'sha256'
    }
    
    # ML Model Settings
    MODEL_CONFIG = {
        'model_path': 'models/laptop_price_model.pkl',
        'backup_model_path': 'models/backup_laptop_price_model.pkl',
        'retrain_threshold': 1000,  # Retrain after N predictions
        'confidence_threshold': 0.8,
        'price_bounds': {
            'min_price': 10000,
            'max_price': 500000
        }
    }
    
    # Logging Configuration
    LOGGING = {
        'level': 'INFO',
        'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        'date_format': '%Y-%m-%d %H:%M:%S',
        'max_file_size': 10 * 1024 * 1024,  # 10MB
        'backup_count': 5
    }
    
    # File Paths
    BASE_DIR = Path(__file__).parent.parent
    LOGS_DIR = BASE_DIR / 'logs'
    MODELS_DIR = BASE_DIR / 'models'
    DATA_DIR = BASE_DIR / 'data'
    
    # UI Configuration
    UI_CONFIG = {
        'page_title': APP_NAME,
        'page_icon': '💻',
        'layout': 'wide',
        'sidebar_state': 'collapsed',
        'theme': 'light'
    }
    
    # Validation Rules
    VALIDATION_RULES = {
        'username': {
            'min_length': 3,
            'max_length': 20,
            'pattern': r'^[a-zA-Z0-9_]+$'
        },
        'email': {
            'pattern': r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        },
        'laptop_specs': {
            'weight': {'min': 0.1, 'max': 10.0},
            'screen_size': {'min': 10.0, 'max': 20.0},
            'ram': {'min': 1, 'max': 128},
            'storage': {'min': 0, 'max': 8000}
        }
    }
    
    # Feature Options for ML Model
    LAPTOP_OPTIONS = {
        'companies': [
            'Apple', 'HP', 'Dell', 'Lenovo', 'Asus', 'Acer', 'MSI', 
            'Toshiba', 'Samsung', 'Razer', 'Huawei', 'LG', 'Alienware',
            'Microsoft', 'Google', 'Xiaomi', 'Chuwi', 'Vero', 'Mediacom'
        ],
        'types': [
            'Ultrabook', 'Notebook', 'Gaming', 'Workstation',
            '2 in 1 Convertible', 'Netbook'
        ],
        'cpus': [
            'Intel Core i3', 'Intel Core i5', 'Intel Core i7', 'Intel Core i9',
            'AMD Ryzen 3', 'AMD Ryzen 5', 'AMD Ryzen 7', 'AMD Ryzen 9',
            'Intel Celeron', 'Intel Pentium', 'AMD A6', 'AMD A8', 'AMD A10',
            'AMD A12', 'Intel Atom', 'Intel Core M'
        ],
        'gpus': ['Intel', 'AMD', 'Nvidia'],
        'operating_systems': [
            'Windows 10', 'Windows 11', 'Windows 7', 'macOS',
            'Linux', 'Chrome OS', 'No OS', 'DOS'
        ],
        'resolutions': [
            '1366x768', '1920x1080', '1600x900', '3840x2160',
            '3200x1800', '2880x1800', '2560x1600', '2560x1440',
            '2304x1440', '1440x900', '1280x800'
        ]
    }
    
    # API Rate Limiting (for future API implementation)
    RATE_LIMITING = {
        'predictions_per_hour': 100,
        'registrations_per_hour': 10,
        'login_attempts_per_hour': 20
    }
    
    # Email Configuration (for future email features)
    EMAIL_CONFIG = {
        'smtp_server': os.getenv('SMTP_SERVER', 'smtp.gmail.com'),
        'smtp_port': int(os.getenv('SMTP_PORT', 587)),
        'email_user': os.getenv('EMAIL_USER', ''),
        'email_password': os.getenv('EMAIL_PASSWORD', ''),
        'use_tls': True
    }
    
    # Cache Configuration
    CACHE_CONFIG = {
        'prediction_cache_ttl': 300,  # 5 minutes
        'user_cache_ttl': 1800,       # 30 minutes
        'model_cache_ttl': 3600       # 1 hour
    }
    
    @classmethod
    def create_directories(cls):
        """Create necessary directories if they don't exist"""
        directories = [cls.LOGS_DIR, cls.MODELS_DIR, cls.DATA_DIR]
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
    
    @classmethod
    def get_db_url(cls):
        """Get database connection URL"""
        config = cls.DB_CONFIG
        return f"mysql://{config['user']}:{config['password']}@{config['host']}:{config['port']}/{config['database']}"
    
    @classmethod
    def is_development(cls):
        """Check if running in development mode"""
        return os.getenv('ENVIRONMENT', 'development').lower() == 'development'
    
    @classmethod
    def is_production(cls):
        """Check if running in production mode"""
        return os.getenv('ENVIRONMENT', 'development').lower() == 'production'

# Create directories on import
Settings.create_directories()

# Export settings instance
settings = Settings()