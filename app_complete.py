"""
Career Guidance Application - Main Streamlit Interface
Professional UI with modular design and OOP principles
NOW WITH PARENT MODE - Observer Pattern Integration
NOW WITH ADMIN PANEL - Complete Management System
"""

import streamlit as st
from auth_manager import AuthManager
from parent_auth_manager import ParentAuthManager
from admin_manager import AdminManager
from models import Student, TenthGradeAssessment, TwelfthGradeAssessment
from parent_models import StudentWithObserver, Parent
from parent_dashboard import ParentDashboard
from skill_analyzer import SkillGapAnalyzer
from exam_tracker import ExamDeadlineManager
from confidence_scorer import ConfidenceExplainer
import plotly.graph_objects as go
import plotly.express as px


class CareerGuidanceApp:
    """Main application class orchestrating the career guidance system"""
    
    def __init__(self):
        self.auth_manager = AuthManager()
        self.parent_auth_manager = ParentAuthManager()
        self.admin_manager = AdminManager()
        self._initialize_session_state()
        self._configure_page()
    
    def _configure_page(self):
        """Configure Streamlit page settings"""
        st.set_page_config(
            page_title="EduDecision - Career Guidance System",
            page_icon="🎓",
            layout="wide",
            initial_sidebar_state="expanded"
        )
        
        # Enhanced Custom CSS with all improvements
        st.markdown("""
            <style>
            /* Import modern font */
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
            
            /* Global styles */
            * {
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            }
            
            html, body, [class*="css"] {
                font-family: 'Inter', sans-serif;
            }
            
            h1, h2, h3, h4, h5, h6 {
                font-weight: 700;
                letter-spacing: -0.5px;
                color: #2c3e50;
            }
            
            p {
                line-height: 1.6;
                color: #7f8c8d;
            }
            
            /* Main header */
            .main-header {
                font-size: 3rem;
                font-weight: 800;
                text-align: center;
                padding: 20px;
                background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin-bottom: 10px;
            }
            
            .sub-header {
                font-size: 1.2rem;
                color: #7f8c8d;
                text-align: center;
                margin-bottom: 30px;
            }
            
            /* Modern metric cards */
            .metric-card {
                background: white;
                padding: 25px;
                border-radius: 15px;
                box-shadow: 0 2px 8px rgba(0,0,0,0.08);
                transition: transform 0.3s, box-shadow 0.3s;
                border-left: 4px solid #667eea;
                margin: 10px 0;
                min-height: 180px;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                text-align: center;
            }
            
            .metric-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 8px 20px rgba(0,0,0,0.15);
            }
            
            .metric-value {
                font-size: 2rem;
                font-weight: 700;
                color: #667eea;
                margin: 10px 0;
                white-space: nowrap;
                overflow: hidden;
                text-overflow: ellipsis;
                max-width: 100%;
            }
            
            .metric-label {
                font-size: 0.85rem;
                color: #7f8c8d;
                text-transform: uppercase;
                letter-spacing: 1px;
                font-weight: 600;
                white-space: nowrap;
                overflow: hidden;
                text-overflow: ellipsis;
                max-width: 100%;
            }
            
            /* Info cards with modern design */
            .info-card {
                background: white;
                padding: 20px;
                border-radius: 12px;
                border-left: 4px solid #17a2b8;
                margin: 10px 0;
                box-shadow: 0 2px 6px rgba(0,0,0,0.06);
                transition: all 0.3s;
            }
            
            .info-card:hover {
                box-shadow: 0 4px 12px rgba(0,0,0,0.1);
            }
            
            .success-card {
                background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
                padding: 20px;
                border-radius: 12px;
                border-left: 4px solid #28a745;
                margin: 10px 0;
                box-shadow: 0 2px 6px rgba(40,167,69,0.1);
            }
            
            .warning-card {
                background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
                padding: 20px;
                border-radius: 12px;
                border-left: 4px solid #ffc107;
                margin: 10px 0;
                box-shadow: 0 2px 6px rgba(255,193,7,0.1);
            }
            
            .error-card {
                background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%);
                padding: 20px;
                border-radius: 12px;
                border-left: 4px solid #dc3545;
                margin: 10px 0;
                box-shadow: 0 2px 6px rgba(220,53,69,0.1);
            }
            
            /* Career cards */
            .career-card {
                background: white;
                border-radius: 15px;
                padding: 25px;
                box-shadow: 0 2px 8px rgba(0,0,0,0.08);
                transition: all 0.3s;
                cursor: pointer;
                border: 2px solid transparent;
                margin: 10px 0;
            }
            
            .career-card:hover {
                transform: translateY(-8px);
                box-shadow: 0 12px 24px rgba(102, 126, 234, 0.2);
                border-color: #667eea;
            }
            
            .career-icon {
                font-size: 3rem;
                margin-bottom: 15px;
            }
            
            .career-title {
                font-size: 1.3rem;
                font-weight: 700;
                color: #2c3e50;
                margin-bottom: 10px;
            }
            
            .career-description {
                font-size: 0.9rem;
                color: #7f8c8d;
                line-height: 1.5;
            }
            
            /* Enhanced buttons */
            .stButton>button {
                width: 100%;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                font-weight: 600;
                border-radius: 10px;
                padding: 12px 24px;
                border: none;
                transition: all 0.3s;
                box-shadow: 0 4px 6px rgba(102, 126, 234, 0.2);
                font-size: 1rem;
            }
            
            .stButton>button:hover {
                transform: translateY(-2px);
                box-shadow: 0 6px 12px rgba(102, 126, 234, 0.3);
                background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
            }
            
            .stButton>button:active {
                transform: translateY(0);
            }
            
            /* Progress bars */
            .stProgress > div > div > div > div {
                background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            }
            
            /* Sidebar styling */
            [data-testid="stSidebar"] {
                background: linear-gradient(180deg, #f8f9fa 0%, #ffffff 100%);
            }
            
            [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
                font-size: 0.95rem;
            }
            
            /* Input fields */
            .stTextInput>div>div>input,
            .stTextArea>div>div>textarea,
            .stSelectbox>div>div>select {
                border-radius: 8px;
                border: 2px solid #e0e0e0;
                padding: 10px;
                transition: all 0.3s;
            }
            
            .stTextInput>div>div>input:focus,
            .stTextArea>div>div>textarea:focus,
            .stSelectbox>div>div>select:focus {
                border-color: #667eea;
                box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
            }
            
            /* Tabs - Better visibility with original colors */
            .stTabs [data-baseweb="tab-list"] {
                gap: 8px;
                background-color: transparent;
            }
            
            .stTabs [data-baseweb="tab"] {
                border-radius: 8px 8px 0 0;
                padding: 12px 24px;
                font-weight: 600;
                font-size: 1rem;
                color: #2c3e50;
                background-color: rgba(255, 255, 255, 0.8);
            }
            
            .stTabs [data-baseweb="tab"]:hover {
                background-color: rgba(255, 255, 255, 0.95);
            }
            
            .stTabs [aria-selected="true"] {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white !important;
            }
            
            /* Loading animation */
            @keyframes spin {
                0% { transform: rotate(0deg); }
                100% { transform: rotate(360deg); }
            }
            
            .loading-spinner {
                border: 4px solid #f3f3f3;
                border-top: 4px solid #667eea;
                border-radius: 50%;
                width: 50px;
                height: 50px;
                animation: spin 1s linear infinite;
                margin: 20px auto;
            }
            
            /* Notification badge */
            .notification-badge {
                position: absolute;
                top: -5px;
                right: -10px;
                background: #f5576c;
                color: white;
                border-radius: 50%;
                width: 20px;
                height: 20px;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 0.7rem;
                font-weight: 700;
            }
            
            /* Skill progress bar */
            .skill-bar-container {
                margin: 15px 0;
            }
            
            .skill-bar-label {
                display: flex;
                justify-content: space-between;
                margin-bottom: 5px;
            }
            
            .skill-bar-label-text {
                font-weight: 600;
                color: #2c3e50;
            }
            
            .skill-bar-bg {
                background: #e0e0e0;
                border-radius: 10px;
                height: 10px;
                overflow: hidden;
            }
            
            .skill-bar-fill {
                height: 100%;
                border-radius: 10px;
                transition: width 0.5s ease;
            }
            
            /* Empty state */
            .empty-state {
                text-align: center;
                padding: 60px 20px;
            }
            
            .empty-state-icon {
                font-size: 5rem;
                opacity: 0.3;
            }
            
            .empty-state-title {
                color: #7f8c8d;
                margin-top: 20px;
                font-size: 1.5rem;
            }
            
            .empty-state-description {
                color: #95a5a6;
                margin-top: 10px;
            }
            
            /* Responsive design */
            @media (max-width: 768px) {
                .main-header {
                    font-size: 2rem !important;
                }
                
                .metric-card {
                    padding: 15px !important;
                }
                
                .metric-value {
                    font-size: 1.8rem !important;
                }
                
                .career-card {
                    padding: 15px !important;
                }
            }
            
            /* Hide Streamlit branding */
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            
            /* Custom scrollbar */
            ::-webkit-scrollbar {
                width: 10px;
                height: 10px;
            }
            
            ::-webkit-scrollbar-track {
                background: #f1f1f1;
            }
            
            ::-webkit-scrollbar-thumb {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                border-radius: 5px;
            }
            
            ::-webkit-scrollbar-thumb:hover {
                background: #764ba2;
            }
            </style>
        """, unsafe_allow_html=True)
    
    def _initialize_session_state(self):
        """Initialize session state variables"""
        if 'logged_in' not in st.session_state:
            st.session_state.logged_in = False
        if 'user_role' not in st.session_state:
            st.session_state.user_role = None  # 'student' or 'parent'
        if 'current_user' not in st.session_state:
            st.session_state.current_user = None
        if 'current_student' not in st.session_state:
            st.session_state.current_student = None
        if 'current_page' not in st.session_state:
            st.session_state.current_page = 'home'
        if 'assessment_started' not in st.session_state:
            st.session_state.assessment_started = False
        if 'answers' not in st.session_state:
            st.session_state.answers = {}
        if 'parent_view' not in st.session_state:
            st.session_state.parent_view = 'overview'
        if 'selected_child' not in st.session_state:
            st.session_state.selected_child = None
    
    # ========== UI HELPER METHODS ==========
    
    def _show_metric_card(self, icon, value, label, color="#667eea"):
        """Display an enhanced metric card"""
        st.markdown(f"""
        <div class="metric-card" style="border-left-color: {color};">
            <div style="font-size: 2.5rem; margin-bottom: 10px;">{icon}</div>
            <div class="metric-value" style="color: {color};">{value}</div>
            <div class="metric-label">{label}</div>
        </div>
        """, unsafe_allow_html=True)
    
    def _show_progress_bar(self, progress, label="Progress"):
        """Display an animated progress bar"""
        progress_html = f"""
        <div style="margin: 20px 0;">
            <div style="display: flex; justify-content: space-between; margin-bottom: 8px;">
                <span style="font-weight: 600; color: #2c3e50;">{label}</span>
                <span style="font-weight: 700; color: #667eea;">{progress}%</span>
            </div>
            <div style="background: #e0e0e0; border-radius: 10px; height: 25px; overflow: hidden;">
                <div style="background: linear-gradient(90deg, #667eea 0%, #764ba2 100%); 
                            height: 100%; width: {progress}%; 
                            transition: width 0.5s ease;
                            display: flex; align-items: center; justify-content: center;
                            color: white; font-weight: 600; font-size: 0.85rem;">
                    {progress}% Complete
                </div>
            </div>
        </div>
        """
        st.markdown(progress_html, unsafe_allow_html=True)
    
    def _show_confidence_circle(self, confidence, size=150):
        """Display circular confidence score"""
        circumference = 2 * 3.14159 * 65
        offset = circumference * (1 - confidence/100)
        
        confidence_html = f"""
        <div style="text-align: center; margin: 20px 0;">
            <svg width="{size}" height="{size}">
                <circle cx="{size/2}" cy="{size/2}" r="65" fill="none" 
                        stroke="#e0e0e0" stroke-width="10"/>
                <circle cx="{size/2}" cy="{size/2}" r="65" fill="none" 
                        stroke="url(#gradient)" stroke-width="10"
                        stroke-dasharray="{circumference}"
                        stroke-dashoffset="{offset}"
                        transform="rotate(-90 {size/2} {size/2})"
                        style="transition: stroke-dashoffset 1s ease;"/>
                <defs>
                    <linearGradient id="gradient" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" style="stop-color:#667eea;stop-opacity:1" />
                        <stop offset="100%" style="stop-color:#764ba2;stop-opacity:1" />
                    </linearGradient>
                </defs>
                <text x="{size/2}" y="{size/2}" text-anchor="middle" dy="7" 
                      style="font-size: 28px; font-weight: 700; fill: #2c3e50;">
                    {confidence}%
                </text>
            </svg>
            <p style="margin-top: 10px; font-weight: 600; color: #7f8c8d; font-size: 0.9rem;">
                Confidence Score
            </p>
        </div>
        """
        st.markdown(confidence_html, unsafe_allow_html=True)
    
    def _show_skill_bar(self, skill_name, proficiency):
        """Display skill proficiency bar"""
        color = "#28a745" if proficiency >= 70 else "#ffc107" if proficiency >= 40 else "#f5576c"
        
        skill_html = f"""
        <div class="skill-bar-container">
            <div class="skill-bar-label">
                <span class="skill-bar-label-text">{skill_name}</span>
                <span style="color: {color}; font-weight: 600;">{proficiency}%</span>
            </div>
            <div class="skill-bar-bg">
                <div class="skill-bar-fill" style="background: {color}; width: {proficiency}%;"></div>
            </div>
        </div>
        """
        st.markdown(skill_html, unsafe_allow_html=True)
    
    def _show_empty_state(self, icon, title, description, button_text=None, button_action=None):
        """Display empty state"""
        st.markdown(f"""
        <div class="empty-state">
            <div class="empty-state-icon">{icon}</div>
            <h3 class="empty-state-title">{title}</h3>
            <p class="empty-state-description">{description}</p>
        </div>
        """, unsafe_allow_html=True)
        
        if button_text and button_action:
            if st.button(button_text):
                button_action()
    
    def _show_loading(self):
        """Display loading spinner"""
        st.markdown("""
        <div style="display: flex; justify-content: center; align-items: center; padding: 40px;">
            <div class="loading-spinner"></div>
        </div>
        """, unsafe_allow_html=True)
    
    def _show_notification_badge(self, icon, count):
        """Display notification icon with badge"""
        if count > 0:
            return f"""
            <div style="position: relative; display: inline-block;">
                <span style="font-size: 1.5rem;">{icon}</span>
                <span class="notification-badge">{count}</span>
            </div>
            """
        return f'<span style="font-size: 1.5rem;">{icon}</span>'
    
    # ========== END UI HELPER METHODS ==========
    
    
    def run(self):
        """Main application run method"""
        if not st.session_state.logged_in:
            self._show_landing_page()
        else:
            if st.session_state.user_role == 'student':
                self._show_dashboard()
            elif st.session_state.user_role == 'parent':
                self._show_parent_dashboard()
            elif st.session_state.user_role == 'admin':
                self._show_admin_dashboard()
            else:
                self._show_dashboard()  # Fallback to student
    
    def _show_landing_page(self):
        """Display landing page with role selection"""
        # Hero Section
        st.markdown("""
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                        padding: 50px 20px; border-radius: 15px; margin-bottom: 30px; text-align: center;">
                <h1 style="font-size: 3rem; font-weight: 800; color: white; margin: 0;">
                    🎓 EduDecision
                </h1>
                <p style="font-size: 1.2rem; color: #f0f0f0; margin-top: 15px;">
                    Your personalized path to academic and career success
                </p>
                <p style="font-size: 1rem; color: #e0e0e0; margin-top: 10px;">
                    ✨ Now with Parent Mode for Family Collaboration
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # Role selection cards
        st.markdown("### 👤 Choose Your Role")
        
        col1, col2 = st.columns(2, gap="large")
        
        with col1:
            st.markdown("""
                <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                            padding: 30px; border-radius: 15px; text-align: center; 
                            box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                    <div style="font-size: 4rem; margin-bottom: 15px;">🎓</div>
                    <h3 style="color: white; margin: 10px 0;">Student Mode</h3>
                    <p style="color: #f0f0f0; font-size: 0.9rem;">
                        📝 Take assessments<br>
                        🎯 Get recommendations<br>
                        📊 Track progress<br>
                        🗺️ Follow roadmap
                    </p>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
                <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
                            padding: 30px; border-radius: 15px; text-align: center; 
                            box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                    <div style="font-size: 4rem; margin-bottom: 15px;">👨‍👩‍👧</div>
                    <h3 style="color: white; margin: 10px 0;">Parent Mode</h3>
                    <p style="color: #f0f0f0; font-size: 0.9rem;">
                        🔔 Get notifications<br>
                        💰 Set budget<br>
                        🌉 Compare careers<br>
                        📊 Monitor progress
                    </p>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Tabs for Student, Parent, and Admin
        tab1, tab2, tab3 = st.tabs(["🎓 Student Login/Signup", "👨‍👩‍👧 Parent Login/Signup", "👨‍💼 Admin Login"])
        
        with tab1:
            self._show_student_auth()
        
        with tab2:
            self._show_parent_auth()
        
        with tab3:
            self._show_admin_auth()
    
    def _show_student_auth(self):
        """Show student login/signup"""
        subtab1, subtab2 = st.tabs(["🔐 Login", "📝 Sign Up"])
        
        with subtab1:
            self._show_login_form()
        
        with subtab2:
            self._show_signup_form()
    
    def _show_parent_auth(self):
        """Show parent login/signup"""
        subtab1, subtab2 = st.tabs(["🔐 Login", "📝 Sign Up"])
        
        with subtab1:
            self._show_parent_login()
        
        with subtab2:
            self._show_parent_signup()
    
    def _show_parent_login(self):
        """Parent login form"""
        st.markdown("### Welcome Back, Parent!")
        
        with st.form("parent_login_form"):
            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            submit = st.form_submit_button("Login as Parent")
            
            if submit:
                if not username or not password:
                    st.error("Please fill in all fields!")
                else:
                    success, parent, message = self.parent_auth_manager.login(username, password)
                    if success:
                        st.session_state.logged_in = True
                        st.session_state.user_role = 'parent'
                        st.session_state.current_user = parent
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)
    
    def _show_parent_signup(self):
        """Parent signup form"""
        st.markdown("### Create Parent Account")
        
        with st.form("parent_signup_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                full_name = st.text_input("Full Name", placeholder="Parent Name")
                username = st.text_input("Username", placeholder="parent123")
                email = st.text_input("Email", placeholder="parent@gmail.com")
            
            with col2:
                phone = st.text_input("Phone Number", placeholder="+91 9876543210")
                password = st.text_input("Password", type="password", placeholder="Minimum 6 characters")
                student_username = st.text_input("Child's Username (Optional)", placeholder="Link to student account")
            
            agree = st.checkbox("I agree to the terms and conditions")
            submit = st.form_submit_button("Sign Up as Parent")
            
            if submit:
                if not all([full_name, username, email, phone, password]):
                    st.error("Please fill in all fields!")
                elif not agree:
                    st.error("Please agree to the terms and conditions!")
                else:
                    success, message = self.parent_auth_manager.register_parent(
                        username, password, email, full_name, phone, student_username if student_username else None
                    )
                    if success:
                        st.success(message + " Please login to continue.")
                    else:
                        st.error(message)
    
    def _show_admin_auth(self):
        """Show admin login"""
        st.markdown("### 👨‍💼 Admin Login")
        st.info("🔐 Default credentials: Username: **admin** | Password: **admin123**")
        
        with st.form("admin_login_form"):
            username = st.text_input("Admin Username", placeholder="Enter admin username")
            password = st.text_input("Admin Password", type="password", placeholder="Enter admin password")
            submit = st.form_submit_button("Login as Admin")
            
            if submit:
                if not username or not password:
                    st.error("Please fill in all fields!")
                else:
                    success, admin, message = self.admin_manager.login(username, password)
                    if success:
                        st.session_state.logged_in = True
                        st.session_state.user_role = 'admin'
                        st.session_state.current_user = admin
                        st.session_state.admin_username = username
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)
    
    def _show_old_landing_page(self):
        """Display original landing page with login/signup"""
        # Left-aligned title at top
        st.markdown('<h1 style="font-size: 2.5rem; font-weight: 700; color: #000; margin: 0; text-align: left;">🎓 Career Guidance System</h1>', unsafe_allow_html=True)
        st.markdown('<p style="font-size: 1.1rem; color: #555; margin-top: 8px; text-align: left;">Your personalized path to academic and career success</p>', unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Full-width hero image with cover
        try:
            st.image("c.jpg", use_container_width=True)
        except:
            st.warning("Image file 'c.jpg' not found. Please add it to the app folder.")
        
        # Login/Signup tabs
        tab1, tab2 = st.tabs(["🔐 Login", "📝 Sign Up"])
        
        with tab1:
            self._show_login_form()
        
        with tab2:
            self._show_signup_form()
        
        # Features section
        st.markdown("---")
        st.markdown("### ✨ Why Choose Our Platform?")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
                <div class="info-card">
                    <h4>🎯 Personalized Assessment</h4>
                    <p>Take our comprehensive interest-based questionnaire designed by education experts.</p>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
                <div class="info-card">
                    <h4>🏆 Expert Recommendations</h4>
                    <p>Get tailored stream and course suggestions based on your unique profile.</p>
                </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
                <div class="info-card">
                    <h4>🏛️ Top Institutions</h4>
                    <p>Discover the best colleges and universities matching your aspirations.</p>
                </div>
            """, unsafe_allow_html=True)
    
    def _show_login_form(self):
        """Display login form"""
        st.markdown("### Welcome Back, Student!")
        
        with st.form("login_form"):
            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            submit = st.form_submit_button("Login as Student")
            
            if submit:
                if not username or not password:
                    st.error("Please fill in all fields!")
                else:
                    success, student, message = self.auth_manager.login(username, password)
                    if success:
                        # Wrap student with Observer pattern
                        student_with_observer = StudentWithObserver(student)
                        
                        # Attach parent observers if any
                        self._attach_parent_observers(student_with_observer, username)
                        
                        st.session_state.logged_in = True
                        st.session_state.user_role = 'student'
                        st.session_state.current_user = student_with_observer
                        st.session_state.current_student = student_with_observer
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)
    
    def _attach_parent_observers(self, student_with_observer: StudentWithObserver, student_username: str):
        """Attach parent observers to student"""
        # Find all parents linked to this student
        all_parents = self.parent_auth_manager.get_all_parents()
        
        for parent_username, parent in all_parents.items():
            if parent.is_student_linked(student_username):
                student_with_observer.attach(parent)
    
    def _show_signup_form(self):
        """Display signup form"""
        st.markdown("### Create Your Account")
        
        with st.form("signup_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                full_name = st.text_input("Full Name", placeholder="John Doe")
                username = st.text_input("Username", placeholder="johndoe123")
                email = st.text_input("Email", placeholder="john@example.com")
            
            with col2:
                age = st.number_input("Age", min_value=14, max_value=25, value=16)
                academic_level = st.selectbox("Current Academic Level", ["10th", "12th"])
                password = st.text_input("Password", type="password", placeholder="Minimum 6 characters")
            
            agree = st.checkbox("I agree to the terms and conditions")
            submit = st.form_submit_button("Sign Up")
            
            if submit:
                if not all([full_name, username, email, password]):
                    st.error("Please fill in all fields!")
                elif not agree:
                    st.error("Please agree to the terms and conditions!")
                else:
                    success, message = self.auth_manager.register_student(
                        username, password, email, full_name, age, academic_level
                    )
                    if success:
                        st.success(message + " Please login to continue.")
                    else:
                        st.error(message)
    
    def _show_dashboard(self):
        """Display main dashboard after login"""
        student = st.session_state.current_student
        
        # Sidebar
        with st.sidebar:
            st.markdown('<div style="background-color: #667eea; color: white; padding: 10px; border-radius: 10px; text-align: center; font-weight: bold;">🎓 Student Mode</div>', unsafe_allow_html=True)
            st.markdown(f"### Welcome, {student.get_full_name()}! 👋")
            st.markdown(f"**Academic Level:** {student.get_academic_level()}")
            st.markdown("---")
            
            menu_options = ["🏠 Home", "📝 Take Assessment", "📊 My Results", "ℹ️ About"]
            # give the radio a stable session key so we can set it programmatically
            choice = st.radio("Navigation", menu_options, key="nav_choice")
            
            st.markdown("---")
            if st.button("🚪 Logout"):
                st.session_state.logged_in = False
                st.session_state.user_role = None
                st.session_state.current_user = None
                st.session_state.current_student = None
                st.session_state.assessment_started = False
                st.session_state.answers = {}
                st.rerun()
        
        # Allow programmatic navigation via `current_page` flag (set elsewhere)
        if 'current_page' in st.session_state and st.session_state.current_page == 'assessment':
            # prefer the programmatic navigation, then clear the flag
            choice = "📝 Take Assessment"
            st.session_state.current_page = 'home'

        # Main content
        if choice == "🏠 Home":
            self._show_home_dashboard()
        elif choice == "📝 Take Assessment":
            self._show_assessment()
        elif choice == "📊 My Results":
            self._show_results()
        elif choice == "ℹ️ About":
            self._show_about()
    
    def _show_home_dashboard(self):
        """Show home dashboard with enhanced UI"""
        student = st.session_state.current_student
        
        st.markdown('<h1 class="main-header">Your Career Journey Dashboard</h1>', unsafe_allow_html=True)
        st.markdown('<p class="sub-header">Track your progress and explore your future</p>', unsafe_allow_html=True)
        
        # Enhanced status cards with icons
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            self._show_metric_card("🎓", student.get_academic_level(), "Academic Level", "#667eea")
        
        with col2:
            status_icon = "✅" if student.is_profile_completed() else "⏳"
            status_text = "Completed" if student.is_profile_completed() else "Pending"
            self._show_metric_card(status_icon, status_text, "Assessment Status", "#28a745" if student.is_profile_completed() else "#ffc107")
        
        with col3:
            recs = len(student.get_recommendations())
            self._show_metric_card("🎯", str(recs), "Recommendations", "#17a2b8")
        
        with col4:
            # Calculate completion percentage
            completion = 100 if student.is_profile_completed() else 0
            self._show_metric_card("📊", f"{completion}%", "Profile Complete", "#764ba2")
        
        st.markdown("---")
        
        # Progress indicator
        if student.is_profile_completed():
            self._show_progress_bar(100, "Your Journey Progress")
        else:
            self._show_progress_bar(25, "Your Journey Progress")
        
        st.markdown("---")
        
        # Quick actions with enhanced cards
        if not student.is_profile_completed():
            st.markdown("""
                <div class="warning-card">
                    <h3 style="margin: 0 0 10px 0; color: #2c3e50;">🎯 Get Started!</h3>
                    <p style="margin: 0; color: #7f8c8d; line-height: 1.6;">
                        Complete your interest assessment to receive personalized career guidance and recommendations tailored to your strengths and interests.
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                if st.button("🚀 Start Assessment Now", key="start_assessment", use_container_width=True):
                    st.session_state.current_page = 'assessment'
                    st.rerun()
        else:
            st.markdown("""
                <div class="success-card">
                    <h3 style="margin: 0 0 10px 0; color: #2c3e50;">🎉 Assessment Completed!</h3>
                    <p style="margin: 0; color: #7f8c8d; line-height: 1.6;">
                        Great job! View your personalized recommendations, skill gaps, career roadmap, and exam deadlines in the 'My Results' section.
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            # Show confidence score if available
            recommendations = student.get_recommendations()
            if recommendations and len(recommendations) > 0:
                primary_rec = recommendations[0]
                confidence = primary_rec.get('confidence_score', 0)
                
                st.markdown("### 🎯 Your Top Recommendation")
                col1, col2 = st.columns([1, 2])
                
                with col1:
                    self._show_confidence_circle(confidence)
                
                with col2:
                    career_name = primary_rec.get('stream') or primary_rec.get('field', 'N/A')
                    st.markdown(f"""
                    <div style="padding: 20px;">
                        <h2 style="color: #667eea; margin: 0 0 15px 0;">{career_name}</h2>
                        <p style="color: #7f8c8d; line-height: 1.6; margin-bottom: 15px;">
                            {primary_rec.get('description', 'Explore this exciting career path!')}
                        </p>
                        <div style="display: flex; gap: 15px; flex-wrap: wrap;">
                            <span style="background: #e8f4f8; padding: 8px 15px; border-radius: 20px; color: #17a2b8; font-weight: 600; font-size: 0.9rem;">
                                💰 {primary_rec.get('avg_salary', 'N/A')}
                            </span>
                            <span style="background: #e8f4f8; padding: 8px 15px; border-radius: 20px; color: #17a2b8; font-weight: 600; font-size: 0.9rem;">
                                📈 {primary_rec.get('growth_prospects', 'Good')} Growth
                            </span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
        
        # Information section with modern cards
        st.markdown("---")
        st.markdown("### 📚 What's Next?")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
                <div class="career-card">
                    <div class="career-icon">📊</div>
                    <h4 class="career-title">View Results</h4>
                    <p class="career-description">
                        Explore your detailed assessment results, aptitude scores, and personalized recommendations.
                    </p>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
                <div class="career-card">
                    <div class="career-icon">🗺️</div>
                    <h4 class="career-title">Career Roadmap</h4>
                    <p class="career-description">
                        Follow a step-by-step guide with milestones to achieve your career goals.
                    </p>
                </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
                <div class="career-card">
                    <div class="career-icon">📚</div>
                    <h4 class="career-title">Skill Development</h4>
                    <p class="career-description">
                        Identify skill gaps and get actionable recommendations to improve.
                    </p>
                </div>
            """, unsafe_allow_html=True)
        
        # Show notifications for students
        st.markdown("---")
        st.markdown("### 📢 Notifications")
        
        student_notifications = self.admin_manager.get_notifications_for_role("Students")
        
        if student_notifications:
            for notif in student_notifications[-3:]:  # Show last 3
                st.markdown(f"""
                <div class="info-card">
                    <strong>📅 {notif['date']}</strong><br>
                    {notif['message']}
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No new notifications")
        
        if student.get_academic_level() == "10th":
            st.markdown("""
                - **Complete the Assessment**: Answer questions about your interests and skills
                - **Review Stream Options**: Explore Science, Commerce, and Arts streams
                - **Find Junior Colleges**: Get recommendations for top institutions
                - **Plan Your Path**: Understand future career opportunities
            """)
        else:
            st.markdown("""
                - **Complete the Assessment**: Discover your ideal career field
                - **Explore Courses**: Learn about trending graduation programs
                - **Check Salary Insights**: Understand career prospects and packages
                - **Find Universities**: Get matched with top colleges nationwide
            """)
    
    def _show_assessment(self):
        """Show assessment questionnaire"""
        student = st.session_state.current_student
        
        st.markdown('<h1 class="main-header">Career Interest Assessment</h1>', unsafe_allow_html=True)
        
        # Create appropriate assessment based on academic level
        if student.get_academic_level() == "10th":
            assessment = TenthGradeAssessment(student)
            st.markdown("### 📋 Stream Selection Questionnaire")
            st.info("Answer these questions to help us recommend the best stream for your 11th and 12th grade.")
        else:
            assessment = TwelfthGradeAssessment(student)
            st.markdown("### 📋 Career Path Questionnaire")
            st.info("Answer these questions to discover your ideal graduation course and career field.")
        
        questions = assessment.generate_questions()
        
        # Progress bar
        answered = len(st.session_state.answers)
        progress = answered / len(questions)
        st.progress(progress)
        st.markdown(f"**Progress:** {answered}/{len(questions)} questions answered")
        
        st.markdown("---")
        
        # Display questions
        with st.form("assessment_form"):
            for question in questions:
                st.markdown(f"### Q{question['id']}: {question['question']}")
                
                # Get current answer if exists
                current_answer = st.session_state.answers.get(question['id'])
                
                # Radio button for options
                answer = st.radio(
                    "Select your answer:",
                    options=list(question['options'].keys()),
                    key=f"q_{question['id']}",
                    index=list(question['options'].keys()).index(current_answer) if current_answer else 0
                )
                
                st.session_state.answers[question['id']] = answer
                st.markdown("---")
            
            col1, col2, col3 = st.columns([1, 1, 1])
            with col2:
                submit = st.form_submit_button("Submit Assessment")
            
            if submit:
                if len(st.session_state.answers) < len(questions):
                    st.error("Please answer all questions before submitting!")
                else:
                    # Calculate scores
                    scores = assessment.calculate_scores(st.session_state.answers)
                    
                    # Generate recommendations
                    recommendations = assessment.generate_recommendations(scores)
                    
                    # Update student record
                    student.set_assessment_results(scores)
                    student.set_recommendations(recommendations)
                    
                    # Save to database
                    self.auth_manager.update_student_results(
                        student.get_username(),
                        scores,
                        recommendations
                    )
                    
                    st.success("✅ Assessment completed successfully!")
                    st.balloons()
                    
                    # Reset answers
                    st.session_state.answers = {}
                    
                    # Wait a moment before rerun
                    import time
                    time.sleep(2)
                    st.rerun()
    
    def _show_results(self):
        """Display assessment results and recommendations with tabbed interface"""
        student = st.session_state.current_student

        st.markdown('<h1 class="main-header">Your Personalized Recommendations</h1>', unsafe_allow_html=True)

        if not student.is_profile_completed():
            st.warning("⚠️ Please complete the assessment first to view recommendations.")
            if st.button("Take Assessment Now"):
                st.session_state.current_page = 'assessment'
                st.rerun()
            return

        # Get results
        scores = student.get_assessment_results()
        recommendations = student.get_recommendations()

        # Create tabs for different features
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📊 Overview",
            "✨ Confidence Breakdown",
            "📚 Skill Gaps",
            "🗺️ Career Roadmap",
            "📅 Exams & Deadlines"
        ])

        with tab1:
            st.markdown("### 📊 Your Interest Profile")

            if student.get_academic_level() == "10th":
                self._visualize_10th_results(scores)
            else:
                self._visualize_12th_results(scores)

            st.markdown("---")
            st.markdown("### 🎯 Recommended Paths")

            for idx, rec in enumerate(recommendations):
                with st.expander(f"{'⭐ PRIMARY' if idx == 0 else '🔸 ALTERNATIVE'}: {rec.get('stream') or rec.get('field')}", expanded=(idx == 0)):
                    self._display_recommendation(rec, student.get_academic_level())

        with tab2:
            st.markdown("### ✨ Confidence Score Breakdown")
            self._show_confidence_breakdown(recommendations, scores)

        with tab3:
            st.markdown("### 📚 Skill Gap Analysis")
            self._show_skill_gap_analysis(student, recommendations)

        with tab4:
            st.markdown("### 🗺️ Your Career Roadmap")
            self._show_career_roadmap_tab(student)

        with tab5:
            st.markdown("### 📅 Entrance Exams & Deadlines")
            self._show_exam_tracker_tab(student, recommendations)
    
    def _visualize_10th_results(self, scores: dict):
        """Visualize 10th grade assessment scores with enhanced styling"""
        # Enhanced Bar chart - Simple and clean
        fig = go.Figure(data=[
            go.Bar(
                x=list(scores.keys()),
                y=list(scores.values()),
                marker=dict(
                    color=list(scores.values()),
                    colorscale=[[0, '#667eea'], [0.5, '#764ba2'], [1, '#f5576c']],
                    line=dict(color='rgba(0,0,0,0)', width=0)
                ),
                text=[],  # No text on bars
                textposition='none',  # No text position
                hovertemplate='<b>%{x}</b><br>Score: %{y}<extra></extra>'
            )
        ])
        
        fig.update_layout(
            title=dict(
                text="Stream Preference Scores",
                font=dict(size=20, color='#2c3e50', family='Inter')
            ),
            xaxis=dict(
                title=dict(
                    text="Stream",
                    font=dict(size=14, color='#7f8c8d', family='Inter')
                ),
                tickfont=dict(size=12, color='#2c3e50', family='Inter'),
                gridcolor='rgba(0,0,0,0.05)'
            ),
            yaxis=dict(
                title=dict(
                    text="Score",
                    font=dict(size=14, color='#7f8c8d', family='Inter')
                ),
                tickfont=dict(size=12, color='#2c3e50', family='Inter'),
                gridcolor='rgba(0,0,0,0.1)'
            ),
            height=400,
            showlegend=False,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(248,249,250,0.5)',
            font=dict(family='Inter'),
            margin=dict(l=60, r=40, t=60, b=60)
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Score breakdown with skill bars
        st.markdown("#### 📊 Score Breakdown")
        total = sum(scores.values())
        for stream, score in sorted(scores.items(), key=lambda x: x[1], reverse=True):
            percentage = (score / total * 100) if total > 0 else 0
            col_a, col_b = st.columns([3, 1])
            with col_a:
                self._show_skill_bar(stream.capitalize(), percentage)
            with col_b:
                st.markdown(f"<p style='text-align: right; font-weight: 600; color: #667eea; margin-top: 15px;'>{score} pts</p>", unsafe_allow_html=True)
    
    def _visualize_12th_results(self, scores: dict):
        """Visualize 12th grade assessment scores with pie chart"""
        # Pie chart for field distribution
        categories = list(scores.keys())
        values = list(scores.values())
        
        fig = go.Figure(data=[go.Pie(
            labels=[cat.replace('_', ' ').title() for cat in categories],
            values=values,
            hole=.4,
            marker=dict(
                colors=['#667eea', '#764ba2', '#f5576c', '#28a745', '#ffc107', '#17a2b8', '#e83e8c'],
                line=dict(color='white', width=2)
            ),
            textfont=dict(size=13, color='white', family='Inter'),
            hovertemplate='<b>%{label}</b><br>Score: %{value}<br>%{percent}<extra></extra>'
        )])
        
        fig.update_layout(
            title=dict(
                text="Field Interest Distribution",
                font=dict(size=20, color='#2c3e50', family='Inter')
            ),
            height=500,
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Inter'),
            margin=dict(l=80, r=80, t=80, b=40)
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Bar chart comparison - without numbers on bars
        sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        
        fig_bar = go.Figure(data=[
            go.Bar(
                x=[s[0].replace('_', ' ').title() for s in sorted_scores],
                y=[s[1] for s in sorted_scores],
                marker=dict(
                    color=[s[1] for s in sorted_scores],
                    colorscale=[[0, '#667eea'], [0.5, '#764ba2'], [1, '#f5576c']],
                    line=dict(color='rgba(0,0,0,0)', width=0)
                ),
                hovertemplate='<b>%{x}</b><br>Score: %{y}<extra></extra>'
            )
        ])
        
        fig_bar.update_layout(
            title=dict(
                text="Career Field Preference Ranking",
                font=dict(size=20, color='#2c3e50', family='Inter')
            ),
            xaxis=dict(
                title=dict(
                    text="Field",
                    font=dict(size=14, color='#7f8c8d', family='Inter')
                ),
                tickfont=dict(size=12, color='#2c3e50', family='Inter'),
                gridcolor='rgba(0,0,0,0.05)'
            ),
            yaxis=dict(
                title=dict(
                    text="Interest Score",
                    font=dict(size=14, color='#7f8c8d', family='Inter')
                ),
                tickfont=dict(size=12, color='#2c3e50', family='Inter'),
                gridcolor='rgba(0,0,0,0.1)'
            ),
            height=400,
            showlegend=False,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(248,249,250,0.5)',
            font=dict(family='Inter'),
            margin=dict(l=60, r=40, t=60, b=60)
        )
        
        st.plotly_chart(fig_bar, use_container_width=True)
    
    def _display_recommendation(self, rec: dict, academic_level: str):
        """Display individual recommendation details"""
        # Percentage-based confidence badge
        confidence_score = rec.get('confidence_score', 50)

        if confidence_score >= 80:
            confidence_badge = f"🟢 {confidence_score}% - Excellent Match"
        elif confidence_score >= 65:
            confidence_badge = f"🟢 {confidence_score}% - Good Match"
        elif confidence_score >= 50:
            confidence_badge = f"🟡 {confidence_score}% - Moderate Match"
        else:
            confidence_badge = f"🔴 {confidence_score}% - Consider Alternatives"

        st.markdown(f"**Confidence: {confidence_badge}**")
        st.markdown("---")
        
        if academic_level == "10th":
            # 10th grade recommendations
            st.markdown("#### 📚 Subjects")
            subjects_cols = st.columns(len(rec.get('subjects', [])))
            for idx, subject in enumerate(rec.get('subjects', [])):
                with subjects_cols[idx]:
                    st.info(subject)
            
            st.markdown("#### 🚀 Career Paths")
            for career in rec.get('career_paths', []):
                st.markdown(f"- {career}")
            
            st.markdown("#### 🏫 Recommended Junior Colleges")
            for college in rec.get('colleges', []):
                # Check if it's from the dataset (has more fields)
                if 'tier' in college and 'rating' in college:
                    st.markdown(f"""
                        <div class="info-card">
                            <strong>{college['name']}</strong> | ⭐ {college.get('rating', 'N/A')}/5.0<br>
                            🏆 {college.get('tier', 'N/A')} | 📊 NAAC: {college.get('naac_grade', 'N/A')} | 🎖️ NIRF Rank: {college.get('nirf_rank', 'N/A')}<br>
                            📍 {college['location']} | 🎯 Cutoff: {college.get('cutoff', 'N/A')}<br>
                            💰 Fees: {college.get('fees', 'N/A')} | 🏠 Hostel: {college.get('hostel_fees', 'N/A')}<br>
                            💼 {college.get('placement', 'N/A')} | 🎓 {college.get('scholarships', 'Merit/Need based')}<br>
                            🏫 Campus: {college.get('campus_size', 'N/A')}
                        </div>
                    """, unsafe_allow_html=True)
                else:
                    # Fallback for old format
                    st.markdown(f"""
                        <div class="info-card">
                            <strong>{college['name']}</strong><br>
                            📍 {college['location']} | 📄 {college.get('type', 'N/A')}
                        </div>
                    """, unsafe_allow_html=True)
            
            st.markdown("#### 📝 Entrance Exams to Prepare")
            exam_cols = st.columns(min(3, len(rec.get('entrance_exams', []))))
            for idx, exam in enumerate(rec.get('entrance_exams', [])):
                with exam_cols[idx % 3]:
                    st.success(exam)
            
            st.markdown("#### 💡 Skills to Develop")
            for skill in rec.get('skills_needed', []):
                st.markdown(f"- {skill}")
        
        else:
            # 12th grade recommendations
            st.markdown("#### 🎓 Recommended Courses")
            for course in rec.get('courses', []):
                st.markdown(f"""
                    <div class="success-card">
                        <h4>{course['name']}</h4>
                        <p><strong>Duration:</strong> {course.get('duration', 'N/A')}</p>
                        <p><strong>Trending Specializations:</strong> {', '.join(course.get('trending_specializations', []))}</p>
                        <p><strong>💰 Average Salary:</strong> {course.get('average_salary', 'N/A')}</p>
                        <p><strong>🌟 Top Package:</strong> {course.get('top_salary', 'N/A')}</p>
                    </div>
                """, unsafe_allow_html=True)
            
            st.markdown("#### 🏛️ Top Colleges & Universities")
            for college in rec.get('top_colleges', []):
                # Check if it's from the dataset (has more fields)
                if 'tier' in college and 'rating' in college:
                    st.markdown(f"""
                        <div class="info-card">
                            <strong>{college['name']}</strong> | ⭐ {college.get('rating', 'N/A')}/5.0<br>
                            🏆 {college.get('tier', 'N/A')} | 📊 NAAC: {college.get('naac_grade', 'N/A')} | 🎖️ NIRF Rank: {college.get('ranking', 'N/A')}<br>
                            📍 {college['location']} | 🎯 {college.get('cutoff', 'N/A')}<br>
                            💰 Fees: {college.get('fees', 'N/A')} | 🏠 Hostel: {college.get('hostel_fees', 'N/A')}<br>
                            💼 {college.get('placement', 'N/A')}<br>
                        </div>
                    """, unsafe_allow_html=True)
                else:
                    # Fallback for old format
                    st.markdown(f"""
                        <div class="info-card">
                            <strong>{college['name']}</strong> - Rank: {college.get('ranking', 'N/A')}<br>
                            📍 {college['location']} | 🎯 Cutoff: {college.get('cutoff', 'N/A')}
                        </div>
                    """, unsafe_allow_html=True)
            
            st.markdown("#### 📝 Entrance Exams")
            exam_text = ", ".join(rec.get('entrance_exams', []))
            st.info(f"**Key Exams:** {exam_text}")
            
            st.markdown("#### 💼 Career Opportunities")
            for opportunity in rec.get('career_opportunities', []):
                st.markdown(f"- {opportunity}")
            
            st.markdown("#### 📈 Growth Prospects")
            st.success(rec.get('growth_prospects', 'Good career prospects in this field'))

    def _show_confidence_breakdown(self, recommendations: list, scores: dict):
        """Display detailed confidence score breakdown"""
        if not recommendations:
            st.info("No recommendations to display")
            return

        primary_rec = recommendations[0]
        confidence_score = primary_rec.get('confidence_score', 50)
        confidence_factors = primary_rec.get('confidence_factors', {})

        # Display overall score
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Overall Confidence", f"{confidence_score}%")

        with col2:
            st.metric("Interest Alignment", f"{confidence_factors.get('interest_score', 0)}%")

        with col3:
            st.metric("Academic Aptitude", f"{confidence_factors.get('aptitude_score', 0)}%")

        # Market demand
        col4, col5 = st.columns(2)
        with col4:
            st.metric("Market Demand", f"{confidence_factors.get('demand_score', 0)}%")

        st.markdown("---")
        st.markdown("### 📈 What This Means")

        explainer = ConfidenceExplainer()
        interpretation = explainer.get_confidence_interpretation(confidence_score)

        st.info(f"""
        **{interpretation['level']} Confidence** {interpretation['emoji']}

        {interpretation['recommendation']}
        """)

        st.markdown("---")
        st.markdown("### 💡 Interpretation")

        if confidence_score >= 80:
            st.success("""
            ✅ **Excellent Match!** Your interests strongly align with this career path.
            You have both the aptitude and market opportunity. Pursue this with focus and determination.
            """)
        elif confidence_score >= 65:
            st.success("""
            ✅ **Good Match!** Your profile shows solid alignment with this career.
            Continue exploring to strengthen your knowledge and skills in this area.
            """)
        elif confidence_score >= 50:
            st.warning("""
            ⚠️ **Moderate Match.** This is a viable option, but you might also want to explore
            alternative paths. Review your other recommendations as well.
            """)
        else:
            st.error("""
            ⚠️ **Consider Alternatives.** While this path is possible, your interests and
            aptitude suggest other options might be better aligned for you.
            """)

    def _show_skill_gap_analysis(self, student: Student, recommendations: list):
        """Display skill gap analysis for recommended careers with enhanced UI"""
        if not recommendations:
            self._show_empty_state("📚", "No Recommendations Yet", "Complete your assessment to see skill gap analysis")
            return

        skill_analyzer = SkillGapAnalyzer()
        primary_rec = recommendations[0]
        career_name = primary_rec.get('stream') or primary_rec.get('field')

        # Map recommendation names to career analyzer names
        career_mapping = {
            'Science': 'Software Engineer',
            'Commerce': 'Business Manager',
            'Arts/Humanities': 'Lawyer',
            'Engineering & Technology': 'Software Engineer',
            'Medical & Healthcare': 'Physician/Doctor',
            'Business & Management': 'Business Manager',
            'Law & Legal Studies': 'Lawyer',
            'Design & Creative Arts': 'UX/UI Designer',
            'Social Sciences & Humanities': 'Lawyer'
        }

        mapped_career = career_mapping.get(career_name, 'Software Engineer')
        
        st.markdown(f"""
        <div class="info-card">
            <h4 style="margin: 0 0 10px 0; color: #2c3e50;">🎯 Analyzing Skills Gap</h4>
            <p style="margin: 0; color: #7f8c8d;">Career Path: <strong>{career_name}</strong></p>
        </div>
        """, unsafe_allow_html=True)

        # Get learning path
        learning_path = skill_analyzer.estimate_learning_path(student.get_skill_profile(), mapped_career)

        if not learning_path:
            st.warning("Unable to analyze skills for this career at the moment.")
            return

        # Display learning timeline with enhanced metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            self._show_metric_card("📚", str(learning_path['missing_skills_count']), "Missing Skills", "#f5576c")
        with col2:
            self._show_metric_card("⏱️", f"{learning_path['estimated_total_months']}mo", "Learning Time", "#ffc107")
        with col3:
            self._show_metric_card("🎯", learning_path['estimated_completion_date'], "Target Date", "#28a745")

        st.markdown("---")
        st.markdown("### 📚 Skills to Develop")

        # Show missing skills with enhanced skill bars
        missing_skills = learning_path['skills_to_learn']

        if missing_skills:
            for skill_data in missing_skills:
                skill_name = skill_data['skill']
                current_level = skill_data['current_level']
                target_level = skill_data['target_level']
                gap = skill_data['gap_to_close']
                importance = skill_data['importance']
                months = skill_data['estimated_months']

                # Priority badge
                priority_color = "#dc3545" if importance == 'High' else "#ffc107" if importance == 'Medium' else "#6c757d"
                priority_icon = "🔴" if importance == 'High' else "🟡" if importance == 'Medium' else "⚪"

                st.markdown(f"""
                <div style="background: white; padding: 20px; border-radius: 12px; margin: 15px 0; 
                            box-shadow: 0 2px 6px rgba(0,0,0,0.06); border-left: 4px solid {priority_color};">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 15px;">
                        <h4 style="margin: 0; color: #2c3e50;">{priority_icon} {skill_name}</h4>
                        <span style="background: {priority_color}; color: white; padding: 5px 12px; 
                                     border-radius: 15px; font-size: 0.8rem; font-weight: 600;">
                            {importance} Priority
                        </span>
                    </div>
                """, unsafe_allow_html=True)
                
                # Current vs Target skill bars
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f"**Current Level:** {current_level}%")
                    self._show_skill_bar(f"Current", current_level)
                
                with col2:
                    st.markdown(f"**Target Level:** {target_level}%")
                    self._show_skill_bar(f"Target", target_level)
                
                st.markdown(f"""
                    <div style="margin-top: 15px;">
                        <p style="color: #7f8c8d; margin: 5px 0;">
                            <strong>⏱️ Estimated Time:</strong> {months} months
                        </p>
                        <p style="color: #7f8c8d; margin: 5px 0;">
                            <strong>📈 Gap to Close:</strong> {gap} points
                        </p>
                    </div>
                """, unsafe_allow_html=True)
                
                # Action items in expander
                with st.expander("📋 View Action Plan"):
                    st.markdown("**Recommended Actions:**")
                    for action in skill_data['action_items']:
                        st.markdown(f"✓ {action}")
                
                st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### ✅ Already Developed Skills")

        current_skills = student.get_skill_profile().get_skills()
        developed = [s for s, level in current_skills.items() if level >= 70]
        
        if developed:
            st.markdown(f"""
            <div class="success-card">
                <h4 style="margin: 0 0 10px 0; color: #2c3e50;">🎉 Great Progress!</h4>
                <p style="margin: 0; color: #7f8c8d;">You've already mastered {len(developed)} important skills!</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Show developed skills with bars
            for skill in developed:
                level = current_skills[skill]
                self._show_skill_bar(skill, level)
        else:
            st.info("Complete your skill assessments to track your developed skills.")

        if developed:
            for skill in developed:
                st.success(f"✓ {skill} ({current_skills[skill]}/100)")
        else:
            st.info("Build strong foundational skills through your current studies.")

    def _show_career_roadmap_tab(self, student: Student):
        """Display career roadmap with milestones"""
        roadmap = student.get_career_roadmap()

        if not roadmap:
            st.warning("Complete the assessment first to see your career roadmap.")
            return

        # Overall progress
        progress = roadmap.get_overall_progress()
        st.progress(int(progress) / 100)
        st.markdown(f"**Overall Progress:** {progress:.1f}%")

        st.markdown("---")

        # Display milestones
        for milestone in roadmap.get_milestones():
            with st.expander(f"{'✅' if milestone.completed else '⏳'} {milestone.stage}: {milestone.title}", expanded=False):
                col1, col2 = st.columns([2, 1])

                with col1:
                    st.markdown(f"**{milestone.description}**")
                    st.markdown(f"📅 Timeline: {milestone.get_timeline_text()}")
                    st.markdown(f"⏱️ Duration: {milestone.duration_months} months")

                with col2:
                    completed = st.checkbox("Mark as Completed", value=milestone.completed, key=f"milestone_{milestone.id}")
                    if completed and not milestone.completed:
                        student.update_milestone_progress(milestone.id)
                        st.success("Milestone marked as completed!")

                st.markdown("**Key Activities:**")
                for activity in milestone.key_activities:
                    st.markdown(f"- {activity}")

                st.markdown("**Success Criteria:**")
                for criteria in milestone.success_criteria:
                    st.markdown(f"✓ {criteria}")

                if milestone.skills_to_develop:
                    st.markdown("**Skills to Develop:**")
                    for skill in milestone.skills_to_develop:
                        st.markdown(f"- {skill}")

    def _show_exam_tracker_tab(self, student: Student, recommendations: list):
        """Display relevant entrance exams and deadlines"""
        exam_manager = ExamDeadlineManager()

        primary_rec = recommendations[0]
        stream = primary_rec.get('stream')
        field = primary_rec.get('field')

        # Get relevant exams
        relevant_exams = exam_manager.get_exams_by_deadline(
            student.get_academic_level(),
            stream=stream,
            field=field
        )

        if not relevant_exams:
            st.info("No specific entrance exams found for this stream/field at the moment.")
            return

        st.info(f"📋 Found {len(relevant_exams)} relevant exams for your profile")

        # Urgent deadlines first
        urgent = [e for e in relevant_exams if e.is_deadline_urgent()]
        if urgent:
            st.markdown("### 🔴 Urgent Deadlines (Next 30 days)")
            for exam in urgent:
                with st.expander(f"⚠️ {exam.get_name()} - {exam.days_until_deadline()} days left"):
                    st.markdown(exam_manager.generate_exam_summary(exam))
                    st.markdown(f"[Register Here]({exam.get_registration_url()})")

        # Other exams
        non_urgent = [e for e in relevant_exams if not e.is_deadline_urgent()]
        if non_urgent:
            st.markdown("### 📅 Upcoming Exams")
            for exam in non_urgent:
                with st.expander(f"{exam.get_name()}"):
                    st.markdown(exam_manager.generate_exam_summary(exam))
                    if exam.get_registration_url():
                        st.markdown(f"[Register Here]({exam.get_registration_url()})")

    def _show_about(self):
        """Show about page"""
        st.markdown('<h1 class="main-header">About EduDecision</h1>', unsafe_allow_html=True)
        
        st.markdown("""
            ### 🎯 Our Mission
            
            To empower students with data-driven, personalized career guidance that helps them make informed 
            decisions about their academic and professional futures.
            
            ### 💡 How It Works
            
            1. **Sign Up**: Create your account with basic information
            2. **Take Assessment**: Complete our comprehensive questionnaire
            3. **Get Recommendations**: Receive personalized stream/course suggestions
            4. **Explore Options**: Learn about colleges, careers, and salary prospects
            
            ### 🛠️ Technology Stack
            
            This application is built using:
            - **Python**: Core programming language
            - **Streamlit**: Interactive web interface
            - **Object-Oriented Programming**: Modular, scalable architecture
            - **Plotly**: Data visualization
            
            ### 📊 Features
            
            #### For 10th Grade Students
            - Stream recommendation (Science, Commerce, Arts)
            - Junior college suggestions
            - Career pathway guidance
            - Skills development roadmap
            
            #### For 12th Grade Students
            - Graduation course recommendations
            - Trending field analysis
            - Salary package insights
            - Top university suggestions
            - Entrance exam guidance
            
            ### 🔒 Privacy & Security
            
            Your data is securely stored and never shared with third parties. We use industry-standard
            encryption for password protection.
            
            ### 📞 Support
            
            For queries or support, please contact: support@careerguidance.com
            
            ---
            
            <div class="info-card">
                <p style="text-align: center; margin: 0;">
                    <strong>Version 1.0.0</strong> | Developed with ❤️ for Students
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    def _show_parent_dashboard(self):
        """Show parent dashboard"""
        parent = st.session_state.current_user
        
        # Sidebar
        with st.sidebar:
            st.markdown('<div style="background-color: #f093fb; color: white; padding: 10px; border-radius: 10px; text-align: center; font-weight: bold;">👨‍👩‍👧 Parent Mode</div>', unsafe_allow_html=True)
            st.markdown(f"### Welcome, {parent.get_full_name()}! 👋")
            
            # Show unread notifications count
            unread = parent.get_unread_count()
            if unread > 0:
                st.markdown(f"🔔 **{unread} New Notifications**")
            
            st.markdown("---")
            
            # Child selection
            linked_students = parent.get_linked_students()
            
            if linked_students:
                st.markdown("**Select Child:**")
                selected_child = st.selectbox(
                    "Child",
                    linked_students,
                    label_visibility="collapsed"
                )
                st.session_state.selected_child = selected_child
            else:
                st.warning("No children linked yet")
                st.session_state.selected_child = None
            
            st.markdown("---")
            
            # Navigation
            menu_options = [
                "🏠 Overview",
                "🔔 Notifications",
                "📊 Child's Progress",
                "💰 Financial ROI",
                "🌉 Bridge View",
                "🎓 Scholarships & Exams",
                "⚙️ Settings"
            ]
            choice = st.radio("Navigation", menu_options)
            
            st.markdown("---")
            if st.button("🚪 Logout"):
                st.session_state.logged_in = False
                st.session_state.user_role = None
                st.session_state.current_user = None
                st.rerun()
        
        # Main content
        dashboard = ParentDashboard(parent, self.auth_manager)
        
        if choice == "🏠 Overview":
            dashboard.show_overview()
        elif choice == "🔔 Notifications":
            dashboard.show_notifications()
        elif choice == "📊 Child's Progress":
            if st.session_state.selected_child:
                dashboard.show_child_progress(st.session_state.selected_child)
            else:
                st.warning("Please link a child account first in Settings")
        elif choice == "💰 Financial ROI":
            dashboard.show_financial_roi_dashboard()
        elif choice == "🌉 Bridge View":
            if st.session_state.selected_child:
                dashboard.show_bridge_view(st.session_state.selected_child)
            else:
                st.warning("Please link a child account first in Settings")
        elif choice == "🎓 Scholarships & Exams":
            if st.session_state.selected_child:
                dashboard.show_scholarship_tracker(st.session_state.selected_child)
            else:
                st.warning("Please link a child account first in Settings")
        elif choice == "⚙️ Settings":
            self._show_parent_settings()
    
    def _show_parent_settings(self):
        """Show parent settings"""
        parent = st.session_state.current_user
        
        st.markdown("### ⚙️ Parent Settings")
        
        # Link new student
        st.markdown("#### 🔗 Link New Student")
        
        with st.form("link_student_form"):
            student_username = st.text_input("Student Username", placeholder="Enter student's username")
            submit = st.form_submit_button("Link Student")
            
            if submit and student_username:
                # Reload parent from file to get latest state
                fresh_parent = self.parent_auth_manager.get_parent(parent.get_username())
                if fresh_parent:
                    st.session_state.current_user = fresh_parent
                    parent = fresh_parent
                
                success, message = self.parent_auth_manager.link_student_to_parent(
                    parent.get_username(),
                    student_username
                )
                if success:
                    # Reload parent object after linking
                    st.session_state.current_user = self.parent_auth_manager.get_parent(parent.get_username())
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
        
        # Show linked students
        st.markdown("#### 👥 Linked Students")
        
        # Reload parent to get latest linked students
        fresh_parent = self.parent_auth_manager.get_parent(parent.get_username())
        if fresh_parent:
            st.session_state.current_user = fresh_parent
            parent = fresh_parent
        
        linked = parent.get_linked_students()
        
        if linked:
            for student_username in linked:
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.info(f"✅ {student_username}")
                with col2:
                    if st.button("Unlink", key=f"unlink_{student_username}"):
                        success, message = self.parent_auth_manager.unlink_student_from_parent(
                            parent.get_username(),
                            student_username
                        )
                        if success:
                            # Reload the parent object from file after unlinking
                            st.session_state.current_user = self.parent_auth_manager.get_parent(parent.get_username())
                            st.success(message)
                            st.rerun()
                        else:
                            st.error(message)
        else:
            st.warning("No students linked yet")
    
    # ========== ADMIN DASHBOARD ==========
    
    def _show_admin_dashboard(self):
        """Display admin dashboard"""
        admin = st.session_state.current_user
        
        # Sidebar
        with st.sidebar:
            st.markdown('<div style="background-color: #dc3545; color: white; padding: 10px; border-radius: 10px; text-align: center; font-weight: bold;">👨‍💼 Admin Panel</div>', unsafe_allow_html=True)
            st.markdown(f"### Welcome, {admin.get('full_name', 'Admin')}! 👋")
            st.markdown("---")
            
            menu_options = [
                "📊 Dashboard",
                "📢 Send Notification",
                "📬 View Notifications",
                "📅 Manage Exams"
            ]
            choice = st.radio("Navigation", menu_options)
            
            st.markdown("---")
            if st.button("🚪 Logout"):
                st.session_state.logged_in = False
                st.session_state.user_role = None
                st.session_state.current_user = None
                st.session_state.admin_username = None
                st.rerun()
        
        # Main content
        if choice == "📊 Dashboard":
            self._show_admin_home()
        elif choice == "📢 Send Notification":
            self._show_send_notification()
        elif choice == "📬 View Notifications":
            self._show_view_notifications()
        elif choice == "📅 Manage Exams":
            self._show_manage_exams()
    
    def _show_admin_home(self):
        """Show admin home dashboard"""
        st.markdown('<h1 class="main-header">Admin Dashboard</h1>', unsafe_allow_html=True)
        st.markdown('<p class="sub-header">Manage your EduDecision System</p>', unsafe_allow_html=True)
        
        # Get statistics
        stats = self.admin_manager.get_statistics()
        
        # Statistics cards
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            self._show_metric_card("🎓", str(stats['students']), "Total Students", "#667eea")
        
        with col2:
            self._show_metric_card("👨‍👩‍👧", str(stats['parents']), "Total Parents", "#f5576c")
        
        with col3:
            self._show_metric_card("📢", str(stats['notifications']), "Notifications", "#28a745")
        
        with col4:
            self._show_metric_card("📅", str(stats['exams']), "Exams", "#ffc107")
        
        st.markdown("---")
        
        # Quick actions
        st.markdown("### 🚀 Quick Actions")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
                <div class="career-card">
                    <div class="career-icon">📢</div>
                    <h4 class="career-title">Send Notification</h4>
                    <p class="career-description">
                        Send announcements to students, parents, or both.
                    </p>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
                <div class="career-card">
                    <div class="career-icon">📅</div>
                    <h4 class="career-title">Manage Exams</h4>
                    <p class="career-description">
                        Add, update, or delete exam information and deadlines.
                    </p>
                </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
                <div class="career-card">
                    <div class="career-icon">📬</div>
                    <h4 class="career-title">View Notifications</h4>
                    <p class="career-description">
                        See all sent notifications and manage them.
                    </p>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Recent activity
        st.markdown("### 📊 Recent Activity")
        
        # Show recent notifications
        notifications = self.admin_manager.get_all_notifications()
        if notifications:
            st.markdown("#### Latest Notifications")
            for notif in notifications[-5:]:  # Show last 5
                st.markdown(f"""
                <div class="info-card">
                    <strong>To:</strong> {notif['target']} | <strong>Date:</strong> {notif['date']}<br>
                    <strong>Message:</strong> {notif['message']}
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No notifications sent yet.")
        
        # Show recent exams
        exams = self.admin_manager.get_all_exams()
        if exams:
            st.markdown("#### Latest Exams")
            for exam in exams[-5:]:  # Show last 5
                st.markdown(f"""
                <div class="info-card">
                    <strong>{exam['name']}</strong><br>
                    📅 Exam Date: {exam['exam_date']} | 📝 Registration: {exam['registration_deadline']}
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No exams added yet.")
    
    def _show_send_notification(self):
        """Send notification to users"""
        st.markdown('<h1 class="main-header">📢 Send Notification</h1>', unsafe_allow_html=True)
        
        st.markdown("""
        <div class="info-card">
            <h4 style="margin: 0 0 10px 0; color: #2c3e50;">📝 Create New Notification</h4>
            <p style="margin: 0; color: #7f8c8d;">Send announcements to students, parents, or both.</p>
        </div>
        """, unsafe_allow_html=True)
        
        with st.form("send_notification_form"):
            # Target selection
            target = st.selectbox(
                "Select Target Audience",
                ["Students", "Parents", "Both"],
                help="Choose who should receive this notification"
            )
            
            # Message input
            message = st.text_area(
                "Notification Message",
                placeholder="Enter your message here...",
                height=150,
                help="Write a clear and concise message"
            )
            
            # Preview
            if message:
                st.markdown("#### 📋 Preview")
                st.markdown(f"""
                <div class="success-card">
                    <strong>To:</strong> {target}<br>
                    <strong>Message:</strong> {message}
                </div>
                """, unsafe_allow_html=True)
            
            # Submit button
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                submit = st.form_submit_button("📤 Send Notification", use_container_width=True)
            
            if submit:
                if not message.strip():
                    st.error("❌ Message cannot be empty!")
                else:
                    success, msg = self.admin_manager.send_notification(target, message)
                    if success:
                        st.success(f"✅ {msg}")
                        st.balloons()
                    else:
                        st.error(f"❌ {msg}")
    
    def _show_view_notifications(self):
        """View all notifications"""
        st.markdown('<h1 class="main-header">📬 View Notifications</h1>', unsafe_allow_html=True)
        
        notifications = self.admin_manager.get_all_notifications()
        
        if not notifications:
            self._show_empty_state(
                "📭",
                "No Notifications Yet",
                "You haven't sent any notifications. Go to 'Send Notification' to create one."
            )
            return
        
        st.markdown(f"### Total Notifications: {len(notifications)}")
        
        # Filter options
        filter_target = st.selectbox(
            "Filter by Target",
            ["All", "Students", "Parents", "Both"]
        )
        
        # Filter notifications
        if filter_target != "All":
            filtered_notifications = [n for n in notifications if n['target'] == filter_target]
        else:
            filtered_notifications = notifications
        
        st.markdown(f"Showing {len(filtered_notifications)} notification(s)")
        st.markdown("---")
        
        # Display notifications
        for idx, notif in enumerate(reversed(filtered_notifications)):
            actual_idx = len(notifications) - 1 - idx
            
            # Color code by target
            if notif['target'] == "Students":
                border_color = "#667eea"
            elif notif['target'] == "Parents":
                border_color = "#f5576c"
            else:
                border_color = "#28a745"
            
            col1, col2 = st.columns([5, 1])
            
            with col1:
                st.markdown(f"""
                <div style="background: white; padding: 20px; border-radius: 12px; margin: 10px 0; 
                            box-shadow: 0 2px 6px rgba(0,0,0,0.06); border-left: 4px solid {border_color};">
                    <div style="display: flex; justify-content: space-between; margin-bottom: 10px;">
                        <strong style="color: {border_color};">📢 To: {notif['target']}</strong>
                        <span style="color: #7f8c8d; font-size: 0.9rem;">📅 {notif['date']}</span>
                    </div>
                    <p style="color: #2c3e50; margin: 0;">{notif['message']}</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                if st.button("🗑️ Delete", key=f"delete_notif_{actual_idx}"):
                    success, msg = self.admin_manager.delete_notification(actual_idx)
                    if success:
                        st.success(msg)
                        st.rerun()
                    else:
                        st.error(msg)
    
    def _show_manage_exams(self):
        """Manage exams"""
        st.markdown('<h1 class="main-header">📅 Manage Exams</h1>', unsafe_allow_html=True)
        
        # Add new exam section
        st.markdown("### ➕ Add New Exam")
        
        with st.form("add_exam_form"):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                exam_name = st.text_input("Exam Name", placeholder="e.g., JEE Main 2024")
            
            with col2:
                exam_date = st.date_input("Exam Date")
            
            with col3:
                registration_deadline = st.date_input("Registration Deadline")
            
            submit = st.form_submit_button("➕ Add Exam", use_container_width=True)
            
            if submit:
                if not exam_name.strip():
                    st.error("❌ Exam name is required!")
                else:
                    success, msg = self.admin_manager.add_exam(
                        exam_name,
                        str(exam_date),
                        str(registration_deadline)
                    )
                    if success:
                        st.success(f"✅ {msg}")
                        st.rerun()
                    else:
                        st.error(f"❌ {msg}")
        
        st.markdown("---")
        
        # View existing exams
        st.markdown("### 📋 Existing Exams")
        
        exams = self.admin_manager.get_all_exams()
        
        if not exams:
            self._show_empty_state(
                "📅",
                "No Exams Added Yet",
                "Add your first exam using the form above."
            )
            return
        
        st.markdown(f"Total Exams: {len(exams)}")
        
        # Display exams
        for idx, exam in enumerate(exams):
            with st.expander(f"📝 {exam['name']}", expanded=False):
                col1, col2 = st.columns([3, 1])
                
                with col1:
                    st.markdown(f"""
                    **Exam Date:** {exam['exam_date']}  
                    **Registration Deadline:** {exam['registration_deadline']}  
                    **Added On:** {exam['added_on']}
                    """)
                
                with col2:
                    if st.button("🗑️ Delete", key=f"delete_exam_{idx}"):
                        success, msg = self.admin_manager.delete_exam(idx)
                        if success:
                            st.success(msg)
                            st.rerun()
                        else:
                            st.error(msg)


def main():
    """Main entry point"""
    app = CareerGuidanceApp()
    app.run()


if __name__ == "__main__":
    main()

