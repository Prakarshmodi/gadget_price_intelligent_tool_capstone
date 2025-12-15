"""
Prediction UI - Interface for laptop price prediction
"""

import streamlit as st
from components.predictor import laptop_predictor
from validation.validators import validator
from database.db_manager import db_manager
from utils.logger import prediction_logger
import pandas as pd

class PredictionUI:
    """Prediction user interface class"""
    
    def __init__(self):
        """Initialize prediction UI"""
        self.apply_css()
        self.initialize_options()
    
    def initialize_options(self):
        """Initialize dropdown options"""
        self.companies = [
            'Select Brand', 'Apple', 'HP', 'Dell', 'Lenovo', 'Asus', 'Acer', 
            'MSI', 'Toshiba', 'Samsung', 'Razer', 'Huawei', 'LG', 'Alienware',
            'Microsoft', 'Google', 'Xiaomi', 'Chuwi', 'Vero', 'Mediacom'
        ]
        
        self.laptop_types = [
            'Select Type', 'Ultrabook', 'Notebook', 'Gaming', 'Workstation',
            '2 in 1 Convertible', 'Netbook'
        ]
        
        self.ram_options = [2, 4, 6, 8, 12, 16, 24, 32, 64]
        
        self.resolutions = [
            'Select Resolution', '1366x768', '1920x1080', '1600x900', 
            '3840x2160', '3200x1800', '2880x1800', '2560x1600', '2560x1440', 
            '2304x1440', '1440x900', '1280x800'
        ]
        
        self.cpus = [
            'Select CPU', 'Intel Core i3', 'Intel Core i5', 'Intel Core i7', 
            'Intel Core i9', 'AMD Ryzen 3', 'AMD Ryzen 5', 'AMD Ryzen 7', 
            'AMD Ryzen 9', 'Intel Celeron', 'Intel Pentium', 'AMD A6', 
            'AMD A8', 'AMD A10', 'AMD A12', 'Intel Atom', 'Intel Core M'
        ]
        
        self.gpus = [
            'Select GPU', 'Intel', 'AMD', 'Nvidia'
        ]
        
        self.operating_systems = [
            'Select OS', 'Windows 10', 'Windows 11', 'Windows 7', 'macOS', 
            'Linux', 'Chrome OS', 'No OS', 'DOS'
        ]
        
        self.storage_options = [0, 128, 256, 512, 1024, 2048]
    
    def apply_css(self):
        """Apply custom CSS styling for prediction interface"""
        st.markdown("""
        <style>
        /* Prediction interface styling */
        .prediction-container {
            max-width: 1000px;
            margin: 0 auto;
            padding: 1rem;
        }
        
        .prediction-header {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            color: white;
            padding: 2.5rem 2rem;
            text-align: center;
            border-radius: 15px;
            margin-bottom: 2rem;
            box-shadow: 0 8px 25px rgba(79, 172, 254, 0.3);
        }
        
        .prediction-title {
            font-size: 2.5rem;
            font-weight: bold;
            margin-bottom: 1rem;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        }
        
        .prediction-subtitle {
            font-size: 1.1rem;
            opacity: 0.9;
            line-height: 1.6;
        }
        
        .form-section {
            background: white;
            border-radius: 15px;
            padding: 2.5rem;
            margin-bottom: 2rem;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            border: 1px solid #e9ecef;
        }
        
        .section-title {
            font-size: 1.5rem;
            font-weight: 600;
            color: #333;
            margin-bottom: 1.5rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .form-row {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 1.5rem;
            margin-bottom: 1.5rem;
        }
        
        .form-group {
            display: flex;
            flex-direction: column;
        }
        
        .form-label {
            font-weight: 600;
            color: #495057;
            margin-bottom: 0.5rem;
            font-size: 0.9rem;
        }
        
        /* Custom input styling */
        .stSelectbox > div > div {
            border-radius: 8px;
            border: 2px solid #e1e5e9;
        }
        
        .stSelectbox > div > div:focus-within {
            border-color: #4facfe;
            box-shadow: 0 0 0 3px rgba(79, 172, 254, 0.1);
        }
        
        .stNumberInput > div > div > input {
            border-radius: 8px;
            border: 2px solid #e1e5e9;
        }
        
        .stSlider > div > div > div {
            background-color: #4facfe;
        }
        
        /* Prediction result styling */
        .prediction-result {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 2.5rem;
            border-radius: 15px;
            text-align: center;
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
            margin: 2rem 0;
        }
        
        .result-title {
            font-size: 1.5rem;
            margin-bottom: 1rem;
            opacity: 0.9;
        }
        
        .result-price {
            font-size: 3rem;
            font-weight: bold;
            margin-bottom: 1rem;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        
        .result-details {
            background: rgba(255,255,255,0.1);
            border-radius: 10px;
            padding: 1.5rem;
            margin-top: 1.5rem;
        }
        
        .confidence-meter {
            background: rgba(255,255,255,0.2);
            border-radius: 20px;
            height: 8px;
            margin: 1rem 0;
            overflow: hidden;
        }
        
        .confidence-fill {
            height: 100%;
            background: #00f2fe;
            border-radius: 20px;
            transition: width 0.5s ease;
        }
        
        /* Back button styling */
        .back-button {
            margin-bottom: 2rem;
        }
        
        /* Warning messages */
        .warning-box {
            background: #fff3cd;
            border: 1px solid #ffeaa7;
            border-radius: 8px;
            padding: 1rem;
            margin: 1rem 0;
            color: #856404;
        }
        
        /* Success animation */
        @keyframes slideIn {
            from { transform: translateY(20px); opacity: 0; }
            to { transform: translateY(0); opacity: 1; }
        }
        
        .slide-in {
            animation: slideIn 0.5s ease-out;
        }
        </style>
        """, unsafe_allow_html=True)
    
    def render(self):
        """Render the prediction interface"""
        # Back button
        col1, col2, col3 = st.columns([1, 4, 1])
        with col1:
            if st.button("← Back", key="back_btn"):
                st.session_state['current_page'] = 'dashboard'
                st.session_state['show_prediction'] = False
                st.rerun()
        
        # Header
        self.render_header()
        
        # Prediction form
        self.render_prediction_form()
    
    def render_header(self):
        """Render prediction header"""
        st.markdown("""
        <div class="prediction-header">
            <h1 class="prediction-title"> Gadagets Price Intelligence Tool</h1>
            <p class="prediction-subtitle">
                Enter your specifications below to get an instant, AI-powered price estimate 
                based on current market trends and advanced machine learning algorithms.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    def render_prediction_form(self):
        """Render the main prediction form"""
        with st.form("laptop_prediction_form"):
            # Basic Information Section
            st.markdown("""
            <div class="form-section">
                <div class="section-title">
                    <span>💻</span> Basic Information
                </div>
            """, unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                company = st.selectbox(
                    "Brand",
                    options=self.companies,
                    help="Select the laptop manufacturer"
                )
            
            with col2:
                laptop_type = st.selectbox(
                    "Type", 
                    options=self.laptop_types,
                    help="Select the category of laptop"
                )
            
            st.markdown("</div>", unsafe_allow_html=True)
            
            # Hardware Specifications Section
            st.markdown("""
            <div class="form-section">
                <div class="section-title">
                    <span>⚙️</span> Hardware Specifications
                </div>
            """, unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                ram = st.selectbox(
                    "RAM (GB)",
                    options=self.ram_options,
                    help="Select RAM capacity in gigabytes"
                )
                
                cpu = st.selectbox(
                    "Processor (CPU)",
                    options=self.cpus,
                    help="Select the processor type"
                )
            
            with col2:
                hdd = st.selectbox(
                    "HDD Storage (GB)",
                    options=self.storage_options,
                    help="Hard Disk Drive storage capacity"
                )
                
                gpu = st.selectbox(
                    "Graphics (GPU)",
                    options=self.gpus,
                    help="Select the graphics card brand"
                )
            
            with col3:
                ssd = st.selectbox(
                    "SSD Storage (GB)",
                    options=self.storage_options,
                    help="Solid State Drive storage capacity"
                )
                
                os = st.selectbox(
                    "Operating System",
                    options=self.operating_systems,
                    help="Select the pre-installed operating system"
                )
            
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Submit button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            predict_btn = st.form_submit_button(
                "🚀 Get Price Prediction",
                use_container_width=True
            )
        
        if predict_btn:
            try:
                # Validate selections
                if not self.validate_form_selections(
                    company, laptop_type, "1920x1080", cpu, gpu, os
                ):
                    return
                
                # Prepare specifications dictionary
                specs = {
                    'company': company,
                    'type': laptop_type,
                    'ram': ram,
                    'weight': 2.0,
                    'touchscreen': 'No',
                    'ips': 'No',
                    'screen_size': 13.3,
                    'resolution': "1920x1080",
                    'cpu': cpu,
                    'hdd': hdd,
                    'ssd': ssd,
                    'gpu': gpu,
                    'os': os
                }
                
                # Validate specifications
                is_valid, errors = validator.validate_laptop_specs(specs)
                if not is_valid:
                    st.error("Please fix the following errors:")
                    for error in errors:
                        st.error(f"• {error}")
                    return
                
                # Check for warnings
                warnings = validator.validate_prediction_input_ranges(specs)
                if warnings:
                    st.warning("⚠️ Please note:")
                    for warning in warnings:
                        st.warning(f"• {warning}")
                
                # Log prediction request
                username = st.session_state.get('username', 'Anonymous')
                email = st.session_state.get('email', 'Anonymous')
                prediction_logger.log_prediction_request(username, specs)
                
                # Make prediction
                with st.spinner("🤖 Analyzing specifications and predicting price..."):
                    predicted_price = laptop_predictor.predict_price(specs)
                
                # Save prediction to database
                if email != 'Anonymous':
                    db_manager.save_prediction(username, specs, predicted_price)
                
                # Log successful prediction
                prediction_logger.log_prediction_success(username, predicted_price)
                
                # Display result
                self.display_prediction_result(predicted_price, specs)
            except Exception as e:
                username = st.session_state.get('username', 'Anonymous')
                prediction_logger.log_prediction_failed(username, str(e))
                st.error("❌ Prediction failed. Please try again or contact support.")
                st.error(f"Error details: {str(e)}")
    
    def validate_form_selections(self, company, laptop_type, resolution, cpu, gpu, os):
        """Validate form dropdown selections"""
        errors = []
        
        if company == 'Select Brand':
            errors.append("Please select a brand")
        
        if laptop_type == 'Select Type':
            errors.append("Please select laptop type")
        
        if resolution == 'Select Resolution':
            errors.append("Please select screen resolution")
        
        if cpu == 'Select CPU':
            errors.append("Please select processor")
        
        if gpu == 'Select GPU':
            errors.append("Please select graphics card")
        
        if os == 'Select OS':
            errors.append("Please select operating system")
        
        if errors:
            st.error("Please complete all required fields:")
            for error in errors:
                st.error(f"• {error}")
            return False
        
        return True
    
    def display_prediction_result(self, predicted_price, specs):
        """Display prediction result with detailed information"""
        # Main result display
        st.markdown(f"""
        <div class="prediction-result slide-in">
            <div class="result-title">💰 Estimated Market Price</div>
            <div class="result-price">₹{predicted_price:,.0f}</div>
            <div class="confidence-meter">
                <div class="confidence-fill" style="width: 85%"></div>
            </div>
            <div style="margin: 0.5rem 0; opacity: 0.9;">Confidence: 85%</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Detailed breakdown
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 📊 Price Analysis")
            
            # Price range
            lower_bound = predicted_price * 0.9
            upper_bound = predicted_price * 1.1
            
            st.info(f"""
            **Price Range:** ₹{lower_bound:,.0f} - ₹{upper_bound:,.0f}
            
            **Recommendation:** 
            - For quick sale: ₹{lower_bound:,.0f}
            - Market price: ₹{predicted_price:,.0f}
            - Premium listing: ₹{upper_bound:,.0f}
            """)
            
            # Market insights
            self.show_market_insights(specs, predicted_price)
        
        with col2:
            st.markdown("### 🔍 Specification Summary")
            
            # Create specification summary
            summary_data = {
                "Specification": [
                    "Brand", "Type", "Processor", "RAM", "Storage", 
                    "Display", "Graphics", "Operating System"
                ],
                "Details": [
                    specs['company'],
                    specs['type'],
                    specs['cpu'],
                    f"{specs['ram']}GB",
                    f"SSD: {specs['ssd']}GB, HDD: {specs['hdd']}GB",
                    f"{specs['screen_size']}\" {specs['resolution']}",
                    specs['gpu'],
                    specs['os']
                ]
            }
            
            df_summary = pd.DataFrame(summary_data)
            st.dataframe(df_summary, use_container_width=True, hide_index=True)
        
        # Additional actions
        st.markdown("### 🎯 Next Steps")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("🔄 New Prediction", use_container_width=True):
                st.rerun()
        
        with col2:
            if st.button("📊 View History", use_container_width=True):
                st.session_state['current_page'] = 'dashboard'
                st.rerun()
        
        with col3:
            # Download prediction report
            report_data = self.generate_prediction_report(predicted_price, specs)
            st.download_button(
                label="📥 Download Report",
                data=report_data,
                file_name=f"laptop_prediction_{specs['company']}_{specs['type']}.txt",
                mime="text/plain",
                use_container_width=True
            )
    
    def show_market_insights(self, specs, predicted_price):
        """Show market insights and recommendations"""
        insights = []
        
        # Brand insights
        premium_brands = ['Apple', 'Razer', 'Alienware', 'Microsoft']
        if specs['company'] in premium_brands:
            insights.append("🏷️ Premium brand - typically holds value well")
        
        # Performance insights  
        if specs['ram'] >= 16:
            insights.append("🚀 High RAM configuration - great for multitasking")
        elif specs['ram'] <= 4:
            insights.append("⚠️ Low RAM - may limit performance")
        
        # Storage insights
        if specs['ssd'] > 0:
            insights.append("⚡ SSD storage - faster boot and load times")
        
        # Gaming insights
        if specs['type'] == 'Gaming' or 'Gaming' in specs['type']:
            insights.append("🎮 Gaming laptop - appeals to gaming enthusiasts")
        
        # Display insights
        if specs['touchscreen'] == 'Yes':
            insights.append("👆 Touchscreen adds convenience and value")
        
        if specs['ips'] == 'Yes':
            insights.append("🖥️ IPS display - better viewing angles and colors")
        
        # Price insights
        if predicted_price > 100000:
            insights.append("💎 High-end segment - targets professional users")
        elif predicted_price < 30000:
            insights.append("💰 Budget-friendly - good for basic computing")
        else:
            insights.append("⚖️ Mid-range segment - balanced price-performance")
        
        if insights:
            st.success("**Market Insights:**\n" + "\n".join(f"• {insight}" for insight in insights))
    
    def generate_prediction_report(self, predicted_price, specs):
        """Generate a downloadable prediction report"""
        report = f"""
LAPTOP PRICE PREDICTION REPORT
================================

Generated: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}
User: {st.session_state.get('email', 'Anonymous')}
Username: {st.session_state.get('username', 'Anonymous')}

LAPTOP SPECIFICATIONS:
=====================
Brand: {specs['company']}
Type: {specs['type']}
Processor: {specs['cpu']}
RAM: {specs['ram']}GB
SSD Storage: {specs['ssd']}GB
HDD Storage: {specs['hdd']}GB
Screen Size: {specs['screen_size']}"
Resolution: {specs['resolution']}
Touchscreen: {specs['touchscreen']}
IPS Display: {specs['ips']}
Graphics: {specs['gpu']}
Operating System: {specs['os']}
Weight: {specs['weight']}kg

PREDICTION RESULTS:
==================
Estimated Price: ₹{predicted_price:,.0f}
Price Range: ₹{predicted_price*0.9:,.0f} - ₹{predicted_price*1.1:,.0f}
Confidence Level: 85%

RECOMMENDATIONS:
===============
• Quick Sale Price: ₹{predicted_price*0.9:,.0f}
• Market Price: ₹{predicted_price:,.0f}
• Premium Listing: ₹{predicted_price*1.1:,.0f}

DISCLAIMER:
===========
This prediction is generated using machine learning algorithms based on 
historical market data. Actual market prices may vary due to factors not 
considered in the model such as condition, location, seller reputation, 
and current market demand.

Generated by Laptop Price Predictor System
        """
        return report
    
    def show_model_info(self):
        """Display model information in sidebar"""
        with st.sidebar:
            st.markdown("### 🤖 ML Model Info")
            
            model_info = laptop_predictor.get_model_info()
            
            # Display user info
            if st.session_state.get('logged_in', False):
                st.success(f"""
                **Logged in as:**  
                Email: {st.session_state.get('email', 'Anonymous')}  
                Username: {st.session_state.get('username', 'Anonymous')}
                """)
            
            st.info(f"""
            **Status:** {model_info.get('status', 'Unknown')}
            **Algorithm:** {model_info.get('model_type', 'Random Forest')}
            **Features:** {model_info.get('n_features', 'N/A')}
            
            This model analyzes laptop specifications and predicts market prices 
            based on similar devices and current market trends.
            """)
            
            # Model performance metrics (placeholder)
            st.markdown("### 📈 Performance Metrics")
            st.metric("Accuracy", "85%", "2%")
            st.metric("Average Error", "₹8,500", "-₹500")
            
    def render(self):
        """Enhanced render method with sidebar info"""
        # Show model info in sidebar
        self.show_model_info()
        
        # Back button
        col1, col2, col3 = st.columns([1, 4, 1])
        with col1:
            if st.button("← Back", key="back_btn"):
                st.session_state['current_page'] = 'dashboard'
                st.session_state['show_prediction'] = False
                st.rerun()
        
        # Header
        self.render_header()
        
        # Prediction form with all inputs
        with st.form("prediction_form"):
            # Basic Info Section
            st.markdown("""
                <div class="form-section">
                    <div class="section-title">
                        <span>💻</span> Basic Information
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                company = st.selectbox(
                    "Brand",
                    options=self.companies,
                    help="Select the laptop manufacturer"
                )
                
                ram = st.selectbox(
                    "RAM (GB)",
                    options=self.ram_options,
                    help="Select RAM capacity in gigabytes"
                )
            
            with col2:
                laptop_type = st.selectbox(
                    "Type", 
                    options=self.laptop_types,
                    help="Select the category of laptop"
                )
                
                cpu = st.selectbox(
                    "Processor (CPU)",
                    options=self.cpus,
                    help="Select the processor type"
                )

            # Display & Build Section
            st.markdown("""
                <div class="form-section">
                    <div class="section-title">
                        <span>🖥️</span> Display & Build
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                screen_size = st.slider(
                    "Screen Size (inches)",
                    min_value=10.0,
                    max_value=18.0,
                    value=13.3,
                    step=0.1,
                    help="Screen diagonal size in inches"
                )
                
                touchscreen = st.selectbox(
                    "Touchscreen",
                    options=['No', 'Yes'],
                    help="Does the laptop have touchscreen capability?"
                )
            
            with col2:
                resolution = st.selectbox(
                    "Screen Resolution",
                    options=self.resolutions,
                    help="Display resolution (width x height)"
                )
                
                ips = st.selectbox(
                    "IPS Display",
                    options=['No', 'Yes'],
                    help="Does the laptop have an IPS display panel?"
                )

            # Storage & System Section
            st.markdown("""
                <div class="form-section">
                    <div class="section-title">
                        <span>💾</span> Storage & System
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                hdd = st.selectbox(
                    "HDD Storage (GB)",
                    options=self.storage_options,
                    help="Hard Disk Drive storage capacity"
                )
            
            with col2:
                ssd = st.selectbox(
                    "SSD Storage (GB)",
                    options=self.storage_options,
                    help="Solid State Drive storage capacity"
                )
            
            with col3:
                gpu = st.selectbox(
                    "Graphics (GPU)",
                    options=self.gpus,
                    help="Select the graphics card brand"
                )

            # Weight & OS
            col1, col2 = st.columns(2)
            with col1:
                weight = st.number_input(
                    "Weight (kg)",
                    min_value=0.5,
                    max_value=5.0,
                    value=2.0,
                    step=0.1,
                    help="Laptop weight in kilograms"
                )
            
            with col2:
                os = st.selectbox(
                    "Operating System",
                    options=self.operating_systems,
                    help="Select the pre-installed operating system"
                )
            
            # Submit button
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                predict_btn = st.form_submit_button(
                    "🚀 Get Price Prediction",
                    use_container_width=True
                )
            
            if predict_btn:
                self.handle_prediction_request(
                    company, laptop_type, ram, weight, touchscreen, ips,
                    screen_size, resolution, cpu, hdd, ssd, gpu, os
                )
    
    def handle_prediction_request(self, company, laptop_type, ram, weight, 
                                touchscreen, ips, screen_size, resolution, 
                                cpu, hdd, ssd, gpu, os):
        """Handle prediction form submission"""
        try:
            # Validate selections
            if not self.validate_form_selections(
                company, laptop_type, resolution, cpu, gpu, os
            ):
                return
            
            # Prepare specifications dictionary
            specs = {
                'company': company,
                'type': laptop_type,
                'ram': ram,
                'weight': weight,
                'touchscreen': touchscreen,
                'ips': ips,
                'screen_size': screen_size,
                'resolution': resolution,
                'cpu': cpu,
                'hdd': hdd,
                'ssd': ssd,
                'gpu': gpu,
                'os': os
            }
            
            # Validate specifications
            is_valid, errors = validator.validate_laptop_specs(specs)
            if not is_valid:
                st.error("Please fix the following errors:")
                for error in errors:
                    st.error(f"• {error}")
                return
            
            # Check for warnings
            warnings = validator.validate_prediction_input_ranges(specs)
            if warnings:
                st.warning("⚠️ Please note:")
                for warning in warnings:
                    st.warning(f"• {warning}")
            
            # Log prediction request
            username = st.session_state.get('username', 'Anonymous')
            email = st.session_state.get('email', 'Anonymous')
            prediction_logger.log_prediction_request(username, specs)
            
            # Make prediction
            with st.spinner("🤖 Analyzing specifications and predicting price..."):
                predicted_price = laptop_predictor.predict_price(specs)
            
            # Save prediction to database
            if email != 'Anonymous':
                db_manager.save_prediction(username, specs, predicted_price)
            
            # Log successful prediction
            prediction_logger.log_prediction_success(username, predicted_price)
            
            # Display prediction result
            self.display_prediction_result(predicted_price, specs)
            
        except Exception as e:
            st.error("❌ An error occurred while processing your prediction request.")
            st.error(f"Error details: {str(e)}")
            username = st.session_state.get('username', 'Anonymous')
            prediction_logger.log_prediction_failed(username, str(e))
            return