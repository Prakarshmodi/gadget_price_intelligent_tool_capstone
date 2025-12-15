import streamlit as st
from templates.auth_ui import AuthUI
from templates.dashboard_ui import DashboardUI
from templates.prediction_ui import PredictionUI
from utils.logger import system_logger

class AppController:
    
    def __init__(self):
        self.configure_page()
        self.initialize_session_state()
    
    def configure_page(self):    #---> streamlit page configuration
        st.set_page_config(
            page_title="Gadgets Price Intelligence Tool",
            layout="wide",
            initial_sidebar_state="collapsed"
        )
    
    def initialize_session_state(self):
        session_vars = {
            'logged_in': False,
            'username': None,
            'current_page': 'auth',
            'show_prediction': False,
            'prediction_data': None
        }
        
        for key, default_value in session_vars.items():
            if key not in st.session_state:
                st.session_state[key] = default_value
    
    def handle_navigation(self):    # ---> navigation between pages
        if not st.session_state.get('logged_in', False):
            st.session_state['current_page'] = 'auth'
        
        if st.session_state.get('show_prediction', False):
            st.session_state['current_page'] = 'prediction'
    
    def show_authentication(self): #--> authentication page display
        auth_ui = AuthUI()
        auth_ui.render()
    
    def show_dashboard(self):  #--> dashboard page display
        dashboard_ui = DashboardUI()
        dashboard_ui.render()
    
    def show_prediction(self):  #  --> prediction page display
        prediction_ui = PredictionUI()
        prediction_ui.render()
    
    def run(self):  #--> main application loop is here
        try:
            self.handle_navigation()
            
            current_page = st.session_state.get('current_page', 'auth')
            
            if current_page == 'auth':
                self.show_authentication()
            elif current_page == 'dashboard':
                self.show_dashboard()
            elif current_page == 'prediction':
                self.show_prediction()
            else:
                system_logger.warning(f"Unknown page requested: {current_page}")
                st.error("Page not found. Redirecting to dashboard...")
                st.session_state['current_page'] = 'dashboard'
                st.rerun()
                
        except Exception as e:
            system_logger.error(f"Application error: {str(e)}")
            st.error("An unexpected error occurred. Please try again.")
            st.error(f"Error details: {str(e)}")