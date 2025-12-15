"""
Dashboard UI - Main dashboard interface after login
"""

import streamlit as st
from auth.auth_service import auth_service
from database.db_manager import db_manager
from utils.logger import system_logger
from datetime import datetime

class DashboardUI:
    """Dashboard user interface class"""
    
    def __init__(self):
        """Initialize dashboard UI"""
        self.apply_css()
    
    def apply_css(self):
        """Apply custom CSS styling for dashboard"""
        st.markdown("""
        <style>
        /* Main dashboard styling */
        .dashboard-container {
            padding: 0;
        }
        
        /* Header section */
        .dashboard-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 3rem 2rem;
            text-align: center;
            margin: -1rem -1rem 2rem -1rem;
            border-radius: 0 0 20px 20px;
        }
        
        .dashboard-title {
            font-size: 3rem;
            font-weight: bold;
            margin-bottom: 1rem;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        
        .dashboard-subtitle {
            font-size: 1.2rem;
            opacity: 0.9;
            max-width: 800px;
            margin: 0 auto;
            line-height: 1.6;
        }
        
        /* User info section */
        .user-info {
            background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
            padding: 2rem;
            border-radius: 15px;
            margin-bottom: 2rem;
            border: 1px solid #dee2e6;
            text-align: center;
        }
        
        .user-welcome {
            font-size: 1.5rem;
            font-weight: 600;
            color: #333;
            margin-bottom: 0.5rem;
        }
        
        .user-stats {
            color: #666;
            font-size: 1rem;
        }
        
        /* Action cards */
        .action-cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem;
            margin: 2rem 0;
        }
        
        .action-card {
            background: white;
            border-radius: 15px;
            padding: 2rem;
            text-align: center;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            transition: all 0.3s ease;
            border: 1px solid #e9ecef;
        }
        
        .action-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        }
        
        .card-icon {
            font-size: 3rem;
            margin-bottom: 1rem;
        }
        
        .card-title {
            font-size: 1.5rem;
            font-weight: 600;
            margin-bottom: 1rem;
            color: #333;
        }
        
        .card-description {
            color: #666;
            margin-bottom: 1.5rem;
            line-height: 1.5;
        }
        
        /* Statistics section */
        .stats-container {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1.5rem;
            margin: 2rem 0;
        }
        
        .stat-card {
            background: white;
            padding: 1.5rem;
            border-radius: 10px;
            text-align: center;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            border-left: 4px solid #667eea;
        }
        
        .stat-number {
            font-size: 2rem;
            font-weight: bold;
            color: #667eea;
            margin-bottom: 0.5rem;
        }
        
        .stat-label {
            color: #666;
            font-size: 0.9rem;
            text-transform: uppercase;
            font-weight: 500;
        }
        
        /* Recent activity */
        .recent-activity {
            background: white;
            padding: 2rem;
            border-radius: 15px;
            margin: 2rem 0;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }
        
        .activity-header {
            font-size: 1.5rem;
            font-weight: 600;
            margin-bottom: 1.5rem;
            color: #333;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .activity-item {
            padding: 1rem;
            border-bottom: 1px solid #e9ecef;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .activity-item:last-child {
            border-bottom: none;
        }
        
        .activity-text {
            flex: 1;
        }
        
        .activity-time {
            color: #666;
            font-size: 0.9rem;
        }
        
        /* Logout section */
        .logout-section {
            text-align: center;
            margin-top: 3rem;
            padding-top: 2rem;
            border-top: 1px solid #e9ecef;
        }
        
        /* Button styling */
        .stButton > button {
            border-radius: 10px;
            border: none;
            padding: 0.75rem 2rem;
            font-weight: 600;
            font-size: 1rem;
            transition: all 0.3s ease;
        }
        
        .primary-btn {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        
        .secondary-btn {
            background: #f8f9fa;
            color: #333;
            border: 2px solid #dee2e6;
        }
        
        .danger-btn {
            background: linear-gradient(135deg, #ff6b6b 0%, #ee5a52 100%);
            color: white;
        }
        </style>
        """, unsafe_allow_html=True)
    
    def render(self):
        """Render the dashboard interface"""
        username = st.session_state.get('username', 'User')
        user_data = auth_service.get_user_data(username)
        
        if not user_data:
            st.error("Unable to load user data. Please login again.")
            self.handle_logout()
            return
        
        # Dashboard header
        self.render_header()
        
        # User information section
        self.render_user_info(username, user_data)
        
        # Quick stats
        self.render_stats(username)
        
        # Main action cards
        self.render_action_cards()
        
        # Recent activity
        self.render_recent_activity(username)
        
        # Logout section
        self.render_logout_section(username)
    
    def render_header(self):
        """Render dashboard header"""
        st.markdown("""
        <div class="dashboard-header">
            <h1 class="dashboard-title">🎯 Laptop Price Intelligence</h1>
            <p class="dashboard-subtitle">
                Advanced machine learning powered price predictions for laptops. 
                Get accurate market valuations and make informed buying decisions.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    def render_user_info(self, username: str, user_data: dict):
        """Render user information section"""
        # Format dates
        created_date = user_data['created_at'].strftime('%B %d, %Y') if user_data['created_at'] else 'Unknown'
        last_login = user_data['last_login'].strftime('%B %d, %Y at %I:%M %p') if user_data['last_login'] else 'First login'
        
        st.markdown(f"""
        <div class="user-info">
            <div class="user-welcome">Welcome back, {username}! 👋</div>
            <div class="user-stats">
                Member since {created_date} • {user_data['login_count']} total logins • Last login: {last_login}
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    def render_stats(self, username: str):
        """Render quick statistics"""
        try:
            # Get user statistics
            predictions = db_manager.get_user_predictions(username, limit=100)
            total_predictions = len(predictions)
            
            # Calculate average prediction if available
            avg_prediction = 0
            if predictions:
                avg_prediction = sum(p['predicted_price'] for p in predictions) / len(predictions)
            
            # Recent predictions count (last 7 days)
            recent_count = 0
            if predictions:
                from datetime import timedelta
                week_ago = datetime.now() - timedelta(days=7)
                recent_count = sum(1 for p in predictions if p['created_at'] >= week_ago)
            
            st.markdown(f"""
            <div class="stats-container">
                <div class="stat-card">
                    <div class="stat-number">{total_predictions}</div>
                    <div class="stat-label">Total Predictions</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">₹{avg_prediction:,.0f}</div>
                    <div class="stat-label">Average Prediction</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{recent_count}</div>
                    <div class="stat-label">This Week</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{user_data['login_count']}</div>
                    <div class="stat-label">Total Sessions</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
        except Exception as e:
            system_logger.error(f"Error rendering stats: {str(e)}")
            st.warning("Unable to load statistics at the moment.")
    
    def render_action_cards(self):
        """Render main action cards"""
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div class="action-card">
                <div class="card-icon">🔍</div>
                <div class="card-title">Price Prediction</div>
                <div class="card-description">Get instant price estimates for laptops using our advanced ML model</div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("🚀 Predict Price", key="predict_btn", use_container_width=True):
                st.session_state['current_page'] = 'prediction'
                st.session_state['show_prediction'] = True
                st.rerun()
        
        with col2:
            st.markdown("""
            <div class="action-card">
                <div class="card-icon">📊</div>
                <div class="card-title">View History</div>
                <div class="card-description">Browse your previous predictions and track pricing trends</div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("📈 View History", key="history_btn", use_container_width=True):
                self.show_prediction_history()
        
        with col3:
            st.markdown("""
            <div class="action-card">
                <div class="card-icon">⚙️</div>
                <div class="card-title">Account Settings</div>
                <div class="card-description">Manage your profile and application preferences</div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("⚙️ Settings", key="settings_btn", use_container_width=True):
                st.info("Account settings feature coming soon!")
    
    def render_recent_activity(self, username: str):
        """Render recent activity section"""
        try:
            recent_predictions = db_manager.get_user_predictions(username, limit=5)
            
            st.markdown("""
            <div class="recent-activity">
                <div class="activity-header">
                    <span>🕐</span> Recent Activity
                </div>
            """, unsafe_allow_html=True)
            
            if recent_predictions:
                for prediction in recent_predictions:
                    time_str = prediction['created_at'].strftime('%b %d, %Y at %I:%M %p')
                    price_str = f"₹{prediction['predicted_price']:,.0f}"
                    laptop_info = f"{prediction['company']} {prediction['type_name']}"
                    
                    st.markdown(f"""
                    <div class="activity-item">
                        <div class="activity-text">
                            <strong>Price Prediction:</strong> {laptop_info} - {price_str}
                        </div>
                        <div class="activity-time">{time_str}</div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="activity-item">
                    <div class="activity-text" style="text-align: center; color: #666; font-style: italic;">
                        No recent activity. Start by making your first prediction!
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)
            
        except Exception as e:
            system_logger.error(f"Error rendering recent activity: {str(e)}")
            st.warning("Unable to load recent activity.")
    
    def show_prediction_history(self):
        """Show prediction history in expandable section"""
        with st.expander("📊 Prediction History", expanded=True):
            try:
                username = st.session_state.get('username')
                predictions = db_manager.get_user_predictions(username, limit=20)
                
                if predictions:
                    # Create a DataFrame for better display
                    import pandas as pd
                    
                    df_data = []
                    for p in predictions:
                        df_data.append({
                            'Date': p['created_at'].strftime('%Y-%m-%d %H:%M'),
                            'Laptop': f"{p['company']} {p['type_name']}",
                            'RAM': f"{p['ram']}GB",
                            'Storage': f"SSD: {p['ssd']}GB, HDD: {p['hdd']}GB",
                            'Predicted Price': f"₹{p['predicted_price']:,.0f}"
                        })
                    
                    df = pd.DataFrame(df_data)
                    st.dataframe(df, use_container_width=True)
                    
                    # Download option
                    csv = df.to_csv(index=False)
                    st.download_button(
                        label="📥 Download History (CSV)",
                        data=csv,
                        file_name=f"prediction_history_{username}.csv",
                        mime="text/csv"
                    )
                else:
                    st.info("No prediction history found. Make your first prediction to see it here!")
                    
            except Exception as e:
                st.error("Unable to load prediction history.")
                system_logger.error(f"Error loading prediction history: {str(e)}")
    
    def render_logout_section(self, username: str):
        """Render logout section"""
        st.markdown("""
        <div class="logout-section">
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("🚪 Logout", key="logout_btn", use_container_width=True):
                self.handle_logout()
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    def handle_logout(self):
        """Handle user logout"""
        try:
            username = st.session_state.get('username', 'Unknown')
            auth_service.logout_user(username)
            
            # Clear session state
            for key in ['logged_in', 'username', 'current_page', 'show_prediction', 'prediction_data']:
                if key in st.session_state:
                    del st.session_state[key]
            
            st.success("Logged out successfully!")
            st.rerun()
            
        except Exception as e:
            system_logger.error(f"Logout error: {str(e)}")
            st.error("Error during logout. Please refresh the page.")