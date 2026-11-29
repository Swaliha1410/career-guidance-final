"""
Career Guidance Application with Parent Mode
Integrated Student and Parent dashboards with Observer Pattern
"""

import streamlit as st
from auth_manager import AuthManager
from parent_auth_manager import ParentAuthManager
from models import Student, TenthGradeAssessment, TwelfthGradeAssessment
from parent_models import StudentWithObserver, Parent
from parent_dashboard import ParentDashboard
from skill_analyzer import SkillGapAnalyzer
from exam_tracker import ExamDeadlineManager
from confidence_scorer import ConfidenceExplainer
import plotly.graph_objects as go
import plotly.express as px


class CareerGuidanceAppWithParentMode:
    """Main application with Student and Parent modes"""
    
    def __init__(self):
        self.auth_manager = AuthManager()
        self.parent_auth_manager = ParentAuthManager()
        self._initialize_session_state()
        self._configure_page()
    
    def _configure_page(self):
        """Configure Streamlit page settings"""
        st.set_page_config(
            page_title="Career Guidance System - Student & Parent Mode",
            page_icon="🎓",
            layout="wide",
            initial_sidebar_state="expanded"
        )
        
        # Custom CSS
        st.markdown("""
            <style>
            .main-header {
                font-size: 3rem;
                font-weight: bold;
                color: #1f77b4;
                text-align: center;
                padding: 20px;
                background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
            .role-badge {
                padding: 5px 15px;
                border-radius: 20px;
                font-weight: bold;
                display: inline-block;
                margin: 10px 0;
            }
            .student-badge {
                background-color: #667eea;
                color: white;
            }
            .parent-badge {
                background-color: #f093fb;
                color: white;
            }
            .info-card {
                background-color: #f0f2f6;
                padding: 20px;
                border-radius: 10px;
                border-left: 5px solid #1f77b4;
                margin: 10px 0;
            }
            .success-card {
                background-color: #d4edda;
                padding: 20px;
                border-radius: 10px;
                border-left: 5px solid #28a745;
                margin: 10px 0;
            }
            .warning-card {
                background-color: #fff3cd;
                padding: 20px;
                border-radius: 10px;
                border-left: 5px solid #ffc107;
                margin: 10px 0;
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
    
    def run(self):
        """Main application run method"""
        if not st.session_state.logged_in:
            self._show_landing_page()
        else:
            if st.session_state.user_role == 'student':
                self._show_student_dashboard()
            elif st.session_state.user_role == 'parent':
                self._show_parent_dashboard()
    
    def _show_landing_page(self):
        """Display landing page with role selection"""
        st.markdown('<h1 style="font-size: 2.5rem; font-weight: 700; color: #000; margin: 0; text-align: left;">🎓 Career Guidance System</h1>', unsafe_allow_html=True)
        st.markdown('<p style="font-size: 1.1rem; color: #555; margin-top: 8px; text-align: left;">Your personalized path to academic and career success - Now with Parent Mode!</p>', unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Role selection
        st.markdown("### 👤 Select Your Role")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
                <div class="info-card">
                    <h4>🎓 Student Mode</h4>
                    <p>Take assessments, get career recommendations, track your progress</p>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
                <div class="info-card">
                    <h4>👨‍👩‍👧 Parent Mode</h4>
                    <p>Monitor your child's progress, set budgets, suggest careers, get notifications</p>
                </div>
            """, unsafe_allow_html=True)
        
        # Tabs for Student and Parent
        tab1, tab2 = st.tabs(["🎓 Student Login/Signup", "👨‍👩‍👧 Parent Login/Signup"])
        
        with tab1:
            self._show_student_auth()
        
        with tab2:
            self._show_parent_auth()
    
    def _show_student_auth(self):
        """Show student login/signup"""
        subtab1, subtab2 = st.tabs(["🔐 Login", "📝 Sign Up"])
        
        with subtab1:
            self._show_student_login()
        
        with subtab2:
            self._show_student_signup()
    
    def _show_student_login(self):
        """Student login form"""
        st.markdown("### Welcome Back, Student!")
        
        with st.form("student_login_form"):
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
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)
    
    def _show_student_signup(self):
        """Student signup form"""
        st.markdown("### Create Student Account")
        
        with st.form("student_signup_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                full_name = st.text_input("Full Name", placeholder="John Doe")
                username = st.text_input("Username", placeholder="johndoe123")
                email = st.text_input("Email", placeholder="john@gmail.com")
            
            with col2:
                age = st.number_input("Age", min_value=14, max_value=25, value=16)
                academic_level = st.selectbox("Current Academic Level", ["10th", "12th"])
                password = st.text_input("Password", type="password", placeholder="Minimum 6 characters")
            
            agree = st.checkbox("I agree to the terms and conditions")
            submit = st.form_submit_button("Sign Up as Student")
            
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
                student_username = st.text_input("Child's Username (Optional)", placeholder="Link to existing student account")
            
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
    
    def _attach_parent_observers(self, student_with_observer: StudentWithObserver, student_username: str):
        """Attach parent observers to student"""
        # Find all parents linked to this student
        all_parents = self.parent_auth_manager.get_all_parents()
        
        for parent_username, parent in all_parents.items():
            if parent.is_student_linked(student_username):
                student_with_observer.attach(parent)
    
    def _show_student_dashboard(self):
        """Show student dashboard (existing functionality)"""
        student = st.session_state.current_user
        
        # Sidebar with role badge
        with st.sidebar:
            st.markdown('<div class="role-badge student-badge">🎓 Student Mode</div>', unsafe_allow_html=True)
            st.markdown(f"### Welcome, {student.get_full_name()}! 👋")
            st.markdown(f"**Academic Level:** {student.get_academic_level()}")
            st.markdown("---")
            
            menu_options = ["🏠 Home", "📝 Take Assessment", "📊 My Results", "ℹ️ About"]
            choice = st.radio("Navigation", menu_options, key="nav_choice")
            
            st.markdown("---")
            if st.button("🚪 Logout"):
                st.session_state.logged_in = False
                st.session_state.user_role = None
                st.session_state.current_user = None
                st.rerun()
        
        # Main content (use existing methods from original app.py)
        if choice == "🏠 Home":
            self._show_student_home()
        elif choice == "📝 Take Assessment":
            self._show_student_assessment()
        elif choice == "📊 My Results":
            self._show_student_results()
        elif choice == "ℹ️ About":
            self._show_about()
    
    def _show_parent_dashboard(self):
        """Show parent dashboard"""
        parent = st.session_state.current_user
        
        # Sidebar
        with st.sidebar:
            st.markdown('<div class="role-badge parent-badge">👨‍👩‍👧 Parent Mode</div>', unsafe_allow_html=True)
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
                st.warning("Please link a child account first")
        elif choice == "💰 Financial ROI":
            dashboard.show_financial_roi_dashboard()
        elif choice == "🌉 Bridge View":
            if st.session_state.selected_child:
                dashboard.show_bridge_view(st.session_state.selected_child)
            else:
                st.warning("Please link a child account first")
        elif choice == "🎓 Scholarships & Exams":
            if st.session_state.selected_child:
                dashboard.show_scholarship_tracker(st.session_state.selected_child)
            else:
                st.warning("Please link a child account first")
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
                success, message = self.parent_auth_manager.link_student_to_parent(
                    parent.get_username(),
                    student_username
                )
                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
        
        # Show linked students
        st.markdown("#### 👥 Linked Students")
        linked = parent.get_linked_students()
        
        if linked:
            for student_username in linked:
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.info(f"✅ {student_username}")
                with col2:
                    if st.button("Unlink", key=f"unlink_{student_username}"):
                        self.parent_auth_manager.unlink_student_from_parent(
                            parent.get_username(),
                            student_username
                        )
                        st.rerun()
        else:
            st.warning("No students linked yet")
    
    # Student dashboard methods (simplified versions - use full implementations from original app.py)
    def _show_student_home(self):
        """Show student home"""
        st.markdown("### 🏠 Student Dashboard")
        st.info("Complete your assessment to get personalized career recommendations!")
    
    def _show_student_assessment(self):
        """Show student assessment"""
        st.markdown("### 📝 Career Assessment")
        st.info("Assessment functionality - integrate from original app.py")
    
    def _show_student_results(self):
        """Show student results"""
        st.markdown("### 📊 Your Results")
        st.info("Results functionality - integrate from original app.py")
    
    def _show_about(self):
        """Show about page"""
        st.markdown("### ℹ️ About")
        st.info("About page - integrate from original app.py")


def main():
    """Main entry point"""
    app = CareerGuidanceAppWithParentMode()
    app.run()


if __name__ == "__main__":
    main()
