import logging
import os
from datetime import datetime
from pathlib import Path

class LoggerService:

    def __init__(self, name: str, log_file: str):  #---> Initialize logger service

        self.name = name
        self.log_file = log_file
        self.logger = self._setup_logger()
    
    def _setup_logger(self):
        """Setup and configure logger"""
        # Create logs directory if it doesn't exist
        logs_dir = Path('logs_auth')
        logs_dir.mkdir(exist_ok=True)
        
        # Create logger
        logger = logging.getLogger(self.name)
        logger.setLevel(logging.INFO)
        
        # Avoid duplicate handlers
        if logger.handlers:
            return logger
        
        # File handler
        file_handler = logging.FileHandler(logs_dir / self.log_file, encoding='utf-8')
        file_handler.setLevel(logging.INFO)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        # Add handlers to logger
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
        return logger
    
    def info(self, message: str):
        """Log info message"""
        self.logger.info(message)
    
    def warning(self, message: str):
        """Log warning message"""
        self.logger.warning(message)
    
    def error(self, message: str):
        """Log error message"""
        self.logger.error(message)
    
    def debug(self, message: str):
        """Log debug message"""
        self.logger.debug(message)
    
    def critical(self, message: str):
        """Log critical message"""
        self.logger.critical(message)

class AuthLogger(LoggerService):
    
    def __init__(self):
        super().__init__('auth_service', 'auth.log')
    
    def log_login_success(self, username: str):
        """Log successful login"""
        self.info(f"LOGIN_SUCCESS - User '{username}' logged in successfully")
    
    def log_login_failed(self, username: str, reason: str):
        """Log failed login attempt"""
        self.warning(f"LOGIN_FAILED - User '{username}' login failed: {reason}")
    
    def log_registration_success(self, username: str, email: str):
        """Log successful registration"""
        self.info(f"REGISTRATION_SUCCESS - New user '{username}' registered with email '{email}'")
    
    def log_registration_failed(self, username: str, email: str, reason: str):
        """Log failed registration attempt"""
        self.warning(f"REGISTRATION_FAILED - Registration failed for '{username}' ({email}): {reason}")
    
    def log_logout(self, username: str):
        """Log user logout"""
        self.info(f"LOGOUT - User '{username}' logged out")
    
    def log_error(self, message: str):
        """Log authentication error"""
        self.error(f"AUTH_ERROR - {message}")

class PredictionLogger(LoggerService):
    
    def __init__(self):
        super().__init__('prediction_service', 'predictions.log')
    
    def log_prediction_request(self, username: str, specs: dict):
        """Log prediction request"""
        self.info(f"PREDICTION_REQUEST - User '{username}' requested prediction for {specs.get('company', 'Unknown')} {specs.get('type', 'Unknown')}")
    
    def log_prediction_success(self, username: str, predicted_price: float):
        """Log successful prediction"""
        self.info(f"PREDICTION_SUCCESS - User '{username}' received prediction: ₹{predicted_price:,.2f}")
    
    def log_prediction_failed(self, username: str, reason: str):
        """Log failed prediction"""
        self.error(f"PREDICTION_FAILED - User '{username}' prediction failed: {reason}")
    
    def log_model_training(self, model_info: dict):
        """Log model training information"""
        self.info(f"MODEL_TRAINING - Model trained: {model_info}")
    
    def log_model_load(self, success: bool, message: str):
        """Log model loading"""
        if success:
            self.info(f"MODEL_LOAD - Model loaded successfully: {message}")
        else:
            self.error(f"MODEL_LOAD - Model load failed: {message}")

class SystemLogger(LoggerService):
    
    def __init__(self):
        super().__init__('system', 'system.log')
    
    def log_startup(self):
        """Log application startup"""
        self.info("APPLICATION_STARTUP - Laptop Price Prediction System started")
    
    def log_shutdown(self):
        """Log application shutdown"""
        self.info("APPLICATION_SHUTDOWN - System shutting down")
    
    def log_database_connection(self, success: bool, message: str):
        """Log database connection status"""
        if success:
            self.info(f"DATABASE_CONNECTION - Connected successfully: {message}")
        else:
            self.error(f"DATABASE_CONNECTION - Connection failed: {message}")
    
    def log_error(self, component: str, error: str):
        """Log system error"""
        self.error(f"SYSTEM_ERROR - {component}: {error}")
    
    def log_performance(self, operation: str, duration: float):
        """Log performance metrics"""
        self.info(f"PERFORMANCE - {operation} took {duration:.2f}ms")

class SecurityLogger(LoggerService):
    
    def __init__(self):
        super().__init__('security', 'security.log')
    
    def log_suspicious_activity(self, username: str, activity: str, details: str):
        """Log suspicious activity"""
        self.warning(f"SUSPICIOUS_ACTIVITY - User '{username}' - {activity}: {details}")
    
    def log_validation_failure(self, field: str, value: str, error: str):
        """Log validation failures"""
        self.warning(f"VALIDATION_FAILURE - Field '{field}' with value '{value[:50]}...' failed: {error}")
    
    def log_rate_limit_exceeded(self, username: str, action: str):
        """Log rate limit violations"""
        self.warning(f"RATE_LIMIT_EXCEEDED - User '{username}' exceeded rate limit for {action}")
    
    def log_injection_attempt(self, username: str, field: str, attempt: str):
        """Log potential injection attempts"""
        self.critical(f"INJECTION_ATTEMPT - User '{username}' in field '{field}': {attempt[:100]}...")

# Global logger instances
system_logger = SystemLogger()
auth_logger = AuthLogger()
prediction_logger = PredictionLogger()
security_logger = SecurityLogger()

# Log system startup
system_logger.log_startup() 