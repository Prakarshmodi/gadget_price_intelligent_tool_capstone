import numpy as np
import pickle
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error
import os
from utils.logger import system_logger

class LaptopPricePredictor:
    """Machine Learning model for predicting laptop prices"""
    
    def __init__(self):
        """Initialize the predictor"""
        self.model = None
        self.is_trained = False
        self.feature_columns = [
            'Company', 'TypeName', 'Ram', 'Weight', 'Touchscreen', 
            'Ips', 'ppi', 'Cpu brand', 'HDD', 'SSD', 'Gpu brand', 'os'
        ]
        self.categorical_features = [0, 1, 7, 10, 11]  # indices of categorical features
        
        # Load or train model
        self.load_or_train_model()
    
    def create_pipeline(self):
        """Create ML pipeline with preprocessing and model"""
        # Step 1: Preprocessing - OneHotEncoder for categorical features
        preprocessor = ColumnTransformer(
            transformers=[
                ('encoder', OneHotEncoder(sparse_output=False, drop='first'), self.categorical_features)
            ],
            remainder='passthrough'
        )
        
        # Step 2: Random Forest Model
        model = RandomForestRegressor(
            n_estimators=100,
            random_state=42,
            max_samples=0.5,
            max_features=0.75,
            max_depth=15,
            n_jobs=-1
        )
        
        # Create pipeline
        pipeline = Pipeline([
            ('preprocessor', preprocessor),
            ('model', model)
        ])
        
        return pipeline
    
    def train_model(self, X_train=None, y_train=None):
        """Train the model with provided data or sample data"""
        try:
            if X_train is None or y_train is None:
                # Create sample training data for demonstration
                X_train, y_train = self.create_sample_data()
            
            # Create and train pipeline
            self.model = self.create_pipeline()
            self.model.fit(X_train, y_train)
            self.is_trained = True
            
            # Save the trained model
            self.save_model()
            
            system_logger.info("Model trained successfully")
            return True
            
        except Exception as e:
            system_logger.error(f"Model training failed: {str(e)}")
            return False
    
    def create_sample_data(self):
        """Create sample training data for demonstration"""
        # Sample data structure matching the expected features
        np.random.seed(42)
        n_samples = 1000
        
        companies = ['Dell', 'HP', 'Lenovo', 'Apple', 'Asus', 'Acer', 'MSI']
        types = ['Ultrabook', 'Gaming', 'Notebook', 'Workstation', '2 in 1 Convertible']
        cpus = ['Intel Core i5', 'Intel Core i7', 'Intel Core i3', 'AMD Ryzen 5', 'AMD Ryzen 7']
        gpus = ['Intel', 'Nvidia', 'AMD']
        operating_systems = ['Windows 10', 'Windows 11', 'macOS', 'No OS']
        
        data = []
        for i in range(n_samples):
            company = np.random.choice(companies)
            type_name = np.random.choice(types)
            ram = np.random.choice([4, 6, 8, 12, 16, 32])
            weight = np.random.uniform(1.0, 3.5)
            touchscreen = np.random.choice([0, 1])
            ips = np.random.choice([0, 1])
            screen_size = np.random.uniform(11.0, 17.3)
            
            # Calculate PPI (pixels per inch)
            resolutions = ['1366x768', '1920x1080', '2560x1440', '3840x2160']
            resolution = np.random.choice(resolutions)
            x_res, y_res = map(int, resolution.split('x'))
            ppi = np.sqrt(x_res**2 + y_res**2) / screen_size
            
            cpu = np.random.choice(cpus)
            hdd = np.random.choice([0, 256, 512, 1024])
            ssd = np.random.choice([0, 128, 256, 512, 1024])
            gpu = np.random.choice(gpus)
            os = np.random.choice(operating_systems)
            
            # Calculate price based on features (simplified formula)
            base_price = 30000
            
            # Company premium
            if company == 'Apple':
                base_price *= 2.0
            elif company in ['Dell', 'HP']:
                base_price *= 1.2
            
            # Type premium
            if type_name == 'Gaming':
                base_price *= 1.5
            elif type_name == 'Workstation':
                base_price *= 1.8
            
            # Feature adjustments
            base_price += ram * 1000
            base_price += ssd * 0.5
            base_price += hdd * 0.2
            if touchscreen:
                base_price += 5000
            if ips:
                base_price += 3000
            
            # Add some noise
            price = base_price * (1 + np.random.normal(0, 0.1))
            price = max(price, 15000)  # Minimum price
            
            data.append([company, type_name, ram, weight, touchscreen, ips, ppi, cpu, hdd, ssd, gpu, os])
        
        X = pd.DataFrame(data, columns=self.feature_columns)
        y = np.array([self.calculate_price_from_features(row) for row in data])
        
        return X, y
    
    def calculate_price_from_features(self, features):
        """Calculate price based on features (for sample data generation)"""
        company, type_name, ram, weight, touchscreen, ips, ppi, cpu, hdd, ssd, gpu, os = features
        
        base_price = 25000
        
        # Company multiplier
        company_multipliers = {
            'Apple': 2.2, 'Dell': 1.3, 'HP': 1.25, 'Lenovo': 1.2,
            'Asus': 1.15, 'Acer': 1.1, 'MSI': 1.4
        }
        base_price *= company_multipliers.get(company, 1.0)
        
        # Type multiplier
        type_multipliers = {
            'Gaming': 1.6, 'Workstation': 1.8, 'Ultrabook': 1.3,
            'Notebook': 1.0, '2 in 1 Convertible': 1.2
        }
        base_price *= type_multipliers.get(type_name, 1.0)
        
        # Feature additions
        base_price += ram * 800
        base_price += ssd * 0.4
        base_price += hdd * 0.15
        base_price += ppi * 10
        
        if touchscreen:
            base_price += 4000
        if ips:
            base_price += 3000
        
        # CPU premium
        if 'i7' in cpu or 'Ryzen 7' in cpu:
            base_price *= 1.3
        elif 'i5' in cpu or 'Ryzen 5' in cpu:
            base_price *= 1.1
        
        # GPU premium
        if gpu == 'Nvidia':
            base_price *= 1.2
        
        return max(base_price, 15000)
    
    def predict_price(self, laptop_specs):
        """Predict laptop price based on specifications"""
        try:
            if not self.is_trained or self.model is None:
                raise Exception("Model not trained")
            
            # Prepare input data
            input_data = self.prepare_input_data(laptop_specs)
            
            # Make prediction
            prediction = self.model.predict(input_data)
            
            # Return predicted price (ensure it's positive)
            predicted_price = max(float(prediction[0]), 10000)
            
            system_logger.info(f"Price prediction made: ₹{predicted_price:,.2f}")
            return predicted_price
            
        except Exception as e:
            system_logger.error(f"Prediction failed: {str(e)}")
            raise Exception(f"Prediction failed: {str(e)}")
    
    def prepare_input_data(self, specs):
        """Prepare input data for prediction"""
        # Calculate PPI from resolution and screen size
        resolution = specs['resolution']
        screen_size = specs['screen_size']
        
        x_res, y_res = map(int, resolution.split('x'))
        ppi = np.sqrt(x_res**2 + y_res**2) / screen_size
        
        # Convert touchscreen and ips to numeric
        touchscreen = 1 if specs['touchscreen'] == 'Yes' else 0
        ips = 1 if specs['ips'] == 'Yes' else 0
        
        # Create feature array
        features = [
            specs['company'],
            specs['type'],
            specs['ram'],
            specs['weight'],
            touchscreen,
            ips,
            ppi,
            specs['cpu'],
            specs['hdd'],
            specs['ssd'],
            specs['gpu'],
            specs['os']
        ]
        
        # Create DataFrame with proper column names
        input_df = pd.DataFrame([features], columns=self.feature_columns)
        
        return input_df
    
    def save_model(self):
        """Save trained model to file"""
        try:
            os.makedirs('models', exist_ok=True)
            with open('models/laptop_price_model.pkl', 'wb') as f:
                pickle.dump(self.model, f)
            system_logger.info("Model saved successfully")
        except Exception as e:
            system_logger.error(f"Failed to save model: {str(e)}")
    
    def load_model(self):
        """Load trained model from file"""
        try:
            with open('models/laptop_price_model.pkl', 'rb') as f:
                self.model = pickle.load(f)
            self.is_trained = True
            system_logger.info("Model loaded successfully")
            return True
        except FileNotFoundError:
            system_logger.info("No saved model found, will train new model")
            return False
        except Exception as e:
            system_logger.error(f"Failed to load model: {str(e)}")
            return False
    
    def load_or_train_model(self):
        """Load existing model or train new one"""
        if not self.load_model():
            system_logger.info("Training new model...")
            self.train_model()
    
    def get_model_info(self):
        """Get model information"""
        if not self.is_trained:
            return {"status": "Not trained"}
        
        return {
            "status": "Trained and ready",
            "model_type": "Random Forest Regressor",
            "features": self.feature_columns,
            "n_features": len(self.feature_columns)
        }

# Global predictor instance
laptop_predictor = LaptopPricePredictor()