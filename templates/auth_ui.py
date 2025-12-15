"""
Authentication UI - User interface for login and registration
"""

import streamlit as st
from auth.auth_service import auth_service
from validation.validators import validator
from utils.logger import auth_logger

class AuthUI:
    """Authentication user interface class"""
    
    def __init__(self):
        """Initialize authentication UI"""
        self.apply_css()
    
    def apply_css(self):
        """Apply custom CSS styling"""
        st.markdown("""
        <style>
        /* Main container styling */
        .main > div {
            padding-top: 2rem;
        }
        
        /* Auth container */
        .auth-container {
            max-width: 450px;
            margin: 0 auto;
            padding: 2rem;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        }
        
        /* Auth form styling */
        .auth-form {
            background: white;
            padding: 2.5rem;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }
        
        /* Title styling */
        .auth-title {
    text-align: center;
    margin-bottom: 2rem;
    color: #fff; /* white text for contrast on black */
    font-size: 2rem;
    font-weight: 600;
    background-color: #000; /* black background */
    padding: 0.5rem 1rem;  /* optional, for better appearance */
    border-radius: 8px; 
        }
        
        /* App title */
        .app-title {
            text-align: center;
            color: white;
            font-size: 2.5rem;
            font-weight: bold;
            margin-bottom: 0.5rem;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        
        .app-subtitle {
            text-align: center;
            color: rgba(255,255,255,0.9);
            font-size: 1.1rem;
            margin-bottom: 2rem;
        }
        
        /* Tab styling */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background-color: #f8f9fa;
            border-radius: 8px;
            padding: 4px;
        }
        
        .stTabs [data-baseweb="tab"] {
            border-radius: 6px;
            padding: 12px 24px;
            font-weight: 500;
        }
        
        /* Form styling */
        .stTextInput > div > div > input {
            border-radius: 8px;
            border: 2px solid #e1e5e9;
            padding: 12px;
            font-size: 16px;
        }
        
        .stTextInput > div > div > input:focus {
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        
        /* Button styling */
        .stButton > button {
            width: 100%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 12px 0;
            font-weight: 600;
            font-size: 16px;
            transition: all 0.3s ease;
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }
        
        /* Checkbox styling */
        .stCheckbox {
            margin: 1rem 0;
        }
        
        /* Error message styling */
        .error-container {
            background: #fee;
            border: 1px solid #fcc;
            border-radius: 6px;
            padding: 1rem;
            margin: 1rem 0;
        }
        
        /* Success message styling */
        .success-container {
            background: #efe;
            border: 1px solid #cfc;
            border-radius: 6px;
            padding: 1rem;
            margin: 1rem 0;
        }
        
        /* Hide Streamlit branding */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        </style>
        """, unsafe_allow_html=True)
    
    def render(self):
        """Render the authentication interface"""
        # App header
        st.markdown("""
        <div class="auth-container">
            <h1 class="app-title">Gadgets Price Predictor</h1>
            <p class="app-subtitle">Get accurate gadgets price powered by machine learning</p>
        """, unsafe_allow_html=True)
        
        # Authentication tabs
        tab1, tab2 = st.tabs(["🔑 Login", "📝 Sign Up"])
        
        with tab1:
            self.render_login_form()
        
        with tab2:
            self.render_registration_form()
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    def render_login_form(self):
        """Render login form"""
        # st.markdown('<div class="auth-form">', unsafe_allow_html=True)
        st.markdown('<h3 class="auth-title">Welcome Back!</h3>', unsafe_allow_html=True)
        
        with st.form("login_form", clear_on_submit=False):
            email = st.text_input(
                "Email",
                placeholder="Enter your email address",
                key="login_email"
            )
            
            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password",
                key="login_password"
            )
            
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                login_btn = st.form_submit_button("🚀 Login", use_container_width=True)
            
            if login_btn:
                self.handle_login(email, password)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    def render_registration_form(self):
        """Render registration form"""
        st.markdown('<div class="auth-form">', unsafe_allow_html=True)
        st.markdown('<h3 class="auth-title">Create Account</h3>', unsafe_allow_html=True)
        
        with st.form("registration_form", clear_on_submit=False):
            username = st.text_input(
                "Username",
                placeholder="Choose a username",
                key="reg_username",
                help="3-20 characters, letters, numbers, and underscores only"
            )
            
            email = st.text_input(
                "Email",
                placeholder="Enter your email address",
                key="reg_email"
            )
            
            password = st.text_input(
                "Password",
                type="password",
                placeholder="Create a strong password",
                key="reg_password",
                help="Minimum 8 characters with uppercase, lowercase, number, and special character"
            )
            
            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                placeholder="Confirm your password",
                key="reg_confirm_password"
            )
            
            terms_accepted = st.checkbox(
                "I agree to the Terms & Conditions and Privacy Policy",
                key="reg_terms"
            )
            
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                register_btn = st.form_submit_button("✨ Create Account", use_container_width=True)
            
            if register_btn:
                self.handle_registration(username, email, password, confirm_password, terms_accepted)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    def handle_login(self, email: str, password: str):
        """Handle login form submission"""
        try:
            # Validate form inputs
            errors = validator.validate_login_form(email, password)
            
            if errors:
                for error in errors:
                    st.error(error)
                return
            
            # Authenticate user
            success, message, username = auth_service.authenticate_user(email, password)
            
            if success:
                # Set session state
                st.session_state['logged_in'] = True
                st.session_state['username'] = username
                st.session_state['email'] = email
                st.session_state['current_page'] = 'dashboard'
                
                st.success(message)
                st.balloons()
                
                # Small delay before rerun to show success message
                import time
                time.sleep(1)
                st.rerun()
            else:
                st.error(message)
                
        except Exception as e:
            st.error("An unexpected error occurred during login. Please try again.")
            auth_logger.log_error(f"Login error for '{email}': {str(e)}")
    
    def handle_registration(self, username: str, email: str, password: str, 
                          confirm_password: str, terms_accepted: bool):
        """Handle registration form submission"""
        try:
            # Validate form inputs
            errors = validator.validate_registration_form(
                username, email, password, confirm_password, terms_accepted
            )
            
            if errors:
                st.error("Please fix the following errors:")
                for error in errors:
                    st.error(f"• {error}")
                return
            
            # Register user
            success, message = auth_service.register_user(username, email, password)
            
            if success:
                st.success(message)
                st.success("🎉 Registration successful! Please switch to the Login tab to sign in.")
                st.balloons()
                
                # Clear form (handled by clear_on_submit=False and manual clearing)
                for key in ['reg_username', 'reg_email', 'reg_password', 'reg_confirm_password', 'reg_terms']:
                    if key in st.session_state:
                        del st.session_state[key]
            else:
                st.error(message)
                
        except Exception as e:
            st.error("An unexpected error occurred during registration. Please try again.")
            auth_logger.log_error(f"Registration error for '{username}': {str(e)}")

    def show_forgot_password(self):
        """Show forgot password option (placeholder for future implementation)"""
        if st.button("Forgot Password?", help="Feature coming soon"):
            st.info("Password reset feature will be available soon. Please contact support.")