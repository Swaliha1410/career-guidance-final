"""
Parent Dashboard UI Components
Streamlit components for Parent Mode features
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from typing import Dict, List
from parent_models import Parent, CareerComparison
from auth_manager import AuthManager


class ParentDashboard:
    """Parent-specific dashboard components"""
    
    def __init__(self, parent: Parent, auth_manager: AuthManager):
        self.parent = parent
        self.auth_manager = auth_manager
    
    def show_overview(self):
        """Show parent dashboard overview"""
        st.markdown("### 👨‍👩‍👧 Parent Dashboard")
        
        # Stats
        col1, col2, col3 = st.columns(3)
        
        with col1:
            linked_count = len(self.parent.get_linked_students())
            st.metric("Linked Children", linked_count)
        
        with col2:
            unread = self.parent.get_unread_count()
            st.metric("Unread Notifications", unread)
        
        with col3:
            budget = self.parent.get_education_budget()
            st.metric("Education Budget", f"₹{budget} Lakhs" if budget > 0 else "Not Set")
        
        st.markdown("---")
        
        # Quick actions
        st.markdown("### 🎯 Quick Actions")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📊 View Child's Progress", use_container_width=True):
                st.session_state.parent_view = 'child_progress'
                st.rerun()
        
        with col2:
            if st.button("💰 Set Education Budget", use_container_width=True):
                st.session_state.parent_view = 'budget_settings'
                st.rerun()
    
    def show_notifications(self):
        """Show parent notifications"""
        st.markdown("### 🔔 Notifications")
        
        # Show admin notifications first
        st.markdown("#### 📢 System Announcements")
        
        from admin_manager import AdminManager
        admin_mgr = AdminManager()
        admin_notifications = admin_mgr.get_notifications_for_role("Parents")
        
        if admin_notifications:
            for notif in admin_notifications[-5:]:  # Show last 5
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
                            padding: 15px; border-radius: 10px; margin: 10px 0; color: white;">
                    <strong>📅 {notif['date']}</strong><br>
                    {notif['message']}
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No system announcements")
        
        st.markdown("---")
        st.markdown("#### 🎓 Child Activity Notifications")
        
        notifications = self.parent.get_notifications()
        
        if not notifications:
            st.info("No notifications yet. You'll be notified when your child completes assessments or milestones.")
            return
        
        # Filter options
        col1, col2 = st.columns([3, 1])
        with col1:
            show_unread = st.checkbox("Show unread only", value=False)
        with col2:
            if st.button("Mark All Read"):
                self.parent.mark_all_read()
                st.success("All notifications marked as read!")
                st.rerun()
        
        # Display notifications
        display_notifications = self.parent.get_notifications(unread_only=show_unread)
        
        for idx, notif in enumerate(reversed(display_notifications)):
            actual_idx = len(display_notifications) - 1 - idx
            
            with st.expander(
                f"{'🔴' if not notif['read'] else '✅'} {notif['message']}", 
                expanded=not notif['read']
            ):
                st.markdown(f"**Time:** {notif['timestamp']}")
                st.markdown(f"**Type:** {notif['event_type']}")
                
                if notif['event_type'] == 'assessment_completed':
                    st.markdown(f"**Career:** {notif['data'].get('primary_career')}")
                    st.markdown(f"**Confidence:** {notif['data'].get('confidence_score')}%")
                
                if not notif['read']:
                    if st.button("Mark as Read", key=f"read_{actual_idx}"):
                        self.parent.mark_notification_read(actual_idx)
                        st.rerun()
    
    def show_child_progress(self, student_username: str):
        """Show detailed child progress"""
        # Get student data
        student_data = self.auth_manager.get_user_data(student_username)
        
        if not student_data:
            st.error("Student data not found.")
            return
        
        st.markdown(f"### 📊 Progress Report: {student_data.get('full_name')}")
        
        # Assessment status
        if not student_data.get('profile_completed'):
            st.warning("⏳ Assessment not yet completed")
            return
        
        # Aptitude Summary (Public - accessible to parents)
        st.markdown("#### 🎯 Aptitude Summary")
        
        results = student_data.get('assessment_results', {})
        recommendations = student_data.get('recommendations', [])
        
        if results:
            # Radar chart for assessment results
            self._show_radar_chart(results, student_data.get('academic_level'))
        
        if recommendations:
            primary_rec = recommendations[0]
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric(
                    "Primary Recommendation",
                    primary_rec.get('stream') or primary_rec.get('field')
                )
            
            with col2:
                confidence = primary_rec.get('confidence_score', 0)
                st.metric("Confidence Score", f"{confidence}%")
            
            # Show top 3 recommendations
            st.markdown("#### 🎓 Top Career Recommendations")
            for idx, rec in enumerate(recommendations[:3], 1):
                career = rec.get('stream') or rec.get('field')
                confidence = rec.get('confidence_score', 0)
                st.info(f"{idx}. **{career}** - {confidence}% confidence")
    
    def _show_radar_chart(self, results: Dict, academic_level: str):
        """Show radar chart of assessment results"""
        categories = list(results.keys())
        values = list(results.values())
        
        # Format category names
        formatted_categories = [cat.replace('_', ' ').title() for cat in categories]
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=formatted_categories,
            fill='toself',
            name='Aptitude Scores',
            marker_color='#667eea'
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, max(values) + 5]
                )
            ),
            showlegend=False,
            title="Child's Aptitude Profile",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    def show_financial_roi_dashboard(self):
        """Show Financial ROI Dashboard"""
        st.markdown("### 💰 Financial ROI Dashboard")
        
        # Budget input
        st.markdown("#### Set Maximum Education Budget")
        
        current_budget = self.parent.get_education_budget()
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            budget = st.number_input(
                "Maximum Budget (in Lakhs per year)",
                min_value=0.0,
                max_value=100.0,
                value=float(current_budget) if current_budget > 0 else 5.0,
                step=0.5,
                help="Enter the maximum amount you can spend on education per year"
            )
        
        with col2:
            if st.button("Save Budget", use_container_width=True):
                self.parent.set_education_budget(budget)
                st.success("Budget saved!")
                st.rerun()
        
        st.markdown("---")
        
        # Show affordable colleges for linked students
        linked_students = self.parent.get_linked_students()
        
        if not linked_students:
            st.info("Link a student account to see college recommendations within your budget.")
            return
        
        for student_username in linked_students:
            student_data = self.auth_manager.get_user_data(student_username)
            
            if not student_data or not student_data.get('recommendations'):
                continue
            
            st.markdown(f"#### 🎓 Affordable Colleges for {student_data.get('full_name')}")
            
            recommendations = student_data.get('recommendations', [])
            primary_rec = recommendations[0]
            
            # Get colleges from recommendation
            colleges = primary_rec.get('top_colleges') or primary_rec.get('colleges', [])
            
            if not colleges:
                st.warning("No college data available yet.")
                continue
            
            # Filter by budget
            affordable = self.parent.filter_colleges_by_budget(colleges)
            
            st.info(f"Found {len(affordable)} out of {len(colleges)} colleges within ₹{budget} Lakhs budget")
            
            # Display affordable colleges
            for college in affordable[:5]:  # Show top 5
                with st.expander(f"✅ {college['name']}"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown(f"**Location:** {college['location']}")
                        st.markdown(f"**Fees:** {college.get('fees', 'N/A')}")
                        if 'rating' in college:
                            st.markdown(f"**Rating:** ⭐ {college['rating']}/5.0")
                    
                    with col2:
                        if 'ranking' in college:
                            st.markdown(f"**Ranking:** {college['ranking']}")
                        if 'placement' in college:
                            st.markdown(f"**Placement:** {college['placement']}")
                        if 'tier' in college:
                            st.markdown(f"**Tier:** {college['tier']}")
    
    def show_bridge_view(self, student_username: str):
        """Show Bridge View - Student vs Parent career comparison"""
        st.markdown("### 🌉 Bridge View: Career Comparison")
        
        st.info("Compare your child's preferred career with your suggestion to find common ground.")
        
        # Get student data
        student_data = self.auth_manager.get_user_data(student_username)
        
        if not student_data or not student_data.get('recommendations'):
            st.warning("Student hasn't completed assessment yet.")
            return
        
        recommendations = student_data.get('recommendations', [])
        primary_rec = recommendations[0]
        
        # Student's preference
        student_career = {
            'career_name': primary_rec.get('stream') or primary_rec.get('field'),
            'confidence_score': primary_rec.get('confidence_score', 0),
            'avg_salary': self._extract_salary_from_rec(primary_rec),
            'growth_prospects': primary_rec.get('growth_prospects', 'Good')
        }
        
        st.markdown("---")
        
        # Parent's suggestion input
        st.markdown("#### 👨‍👩‍👧 Your Career Suggestion")
        
        has_suggestion = self.parent.has_suggested_career(student_username)
        existing_suggestion = self.parent.get_suggested_career(student_username) if has_suggestion else {}
        
        with st.form("parent_suggestion_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                parent_career_name = st.text_input(
                    "Suggested Career",
                    value=existing_suggestion.get('career_name', ''),
                    placeholder="e.g., Government Job, Banking, Teaching"
                )
                
                avg_salary = st.text_input(
                    "Average Salary",
                    value=existing_suggestion.get('avg_salary', ''),
                    placeholder="e.g., ₹8-12 LPA"
                )
            
            with col2:
                stability_score = st.slider(
                    "Stability Score (0-100)",
                    0, 100,
                    value=existing_suggestion.get('stability_score', 75)
                )
                
                job_security = st.selectbox(
                    "Job Security",
                    ["High", "Medium", "Low"],
                    index=["High", "Medium", "Low"].index(existing_suggestion.get('job_security', 'High'))
                )
            
            reason = st.text_area(
                "Reason for Suggestion",
                value=existing_suggestion.get('reason', ''),
                placeholder="Why do you think this career is better? (e.g., job security, stable income, work-life balance)"
            )
            
            submit = st.form_submit_button("Save Suggestion")
            
            if submit and parent_career_name:
                parent_career_data = {
                    'career_name': parent_career_name,
                    'reason': reason,
                    'stability_score': stability_score,
                    'avg_salary': avg_salary,
                    'job_security': job_security
                }
                
                self.parent.set_suggested_career(student_username, parent_career_data)
                st.success("Your suggestion has been saved!")
                st.rerun()
        
        # Show comparison if parent has made a suggestion
        if has_suggestion:
            st.markdown("---")
            st.markdown("#### 📊 Side-by-Side Comparison")
            
            parent_career = self.parent.get_suggested_career(student_username)
            
            # Create comparison
            comparison = CareerComparison.create_comparison(student_career, parent_career)
            
            # Display comparison table
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("##### 🎓 Student's Preference")
                st.markdown(f"**Career:** {comparison['student_preference']['career']}")
                st.markdown(f"**Confidence:** {comparison['student_preference']['confidence']}%")
                st.markdown(f"**Avg Salary:** {comparison['student_preference']['avg_salary']}")
                st.markdown(f"**Growth:** {comparison['student_preference']['growth_prospects']}")
                st.markdown(f"**Based on:** Interest & Aptitude")
            
            with col2:
                st.markdown("##### 👨‍👩‍👧 Parent's Suggestion")
                st.markdown(f"**Career:** {comparison['parent_suggestion']['career']}")
                st.markdown(f"**Stability:** {comparison['parent_suggestion']['stability_score']}%")
                st.markdown(f"**Avg Salary:** {comparison['parent_suggestion']['avg_salary']}")
                st.markdown(f"**Job Security:** {comparison['parent_suggestion']['job_security']}")
                st.markdown(f"**Reason:** {comparison['parent_suggestion']['reason'][:50]}...")
            
            # Comparison metrics
            st.markdown("---")
            st.markdown("#### 🎯 Analysis")
            
            metrics = comparison['comparison_metrics']
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Alignment Score", f"{metrics['alignment_score']}%")
            
            with col2:
                compromise = "Yes ✅" if metrics['compromise_possible'] else "Needs Discussion ⚠️"
                st.metric("Compromise Possible", compromise)
            
            with col3:
                salary_diff = metrics['salary_difference']
                st.metric("Salary Difference", f"₹{salary_diff} LPA")
            
            # Recommendation
            st.markdown("---")
            recommendation = metrics['recommendation']
            
            if "Great alignment" in recommendation:
                st.success(recommendation)
            elif "Moderate alignment" in recommendation:
                st.warning(recommendation)
            else:
                st.error(recommendation)
            
            # Discussion points
            st.markdown("#### 💬 Discussion Points")
            st.markdown("""
            - What aspects of each career are most important to you both?
            - Can you find a middle ground or hybrid career path?
            - Are there specializations within the student's preferred field that offer more stability?
            - Would additional certifications or skills bridge the gap?
            """)
    
    def _extract_salary_from_rec(self, recommendation: Dict) -> str:
        """Extract salary information from recommendation"""
        # Try to get from courses
        courses = recommendation.get('courses', [])
        if courses and len(courses) > 0:
            return courses[0].get('average_salary', 'N/A')
        
        # Fallback
        return 'N/A'
    
    def show_scholarship_tracker(self, student_username: str):
        """Show scholarship and exam tracker for student"""
        st.markdown("### 🎓 Scholarship & Exam Tracker")
        
        student_data = self.auth_manager.get_user_data(student_username)
        
        if not student_data:
            st.error("Student data not found.")
            return
        
        st.info(f"Tracking opportunities for: **{student_data.get('full_name')}**")
        
        # This would integrate with exam_tracker.py
        st.markdown("#### 📝 Upcoming Entrance Exams")
        st.markdown("(Integrated with existing Exam Tracker)")
        
        # Scholarship opportunities
        st.markdown("#### 💰 Scholarship Opportunities")
        
        scholarships = [
            {
                'name': 'National Merit Scholarship',
                'amount': '₹50,000/year',
                'eligibility': '85%+ in 12th',
                'deadline': 'June 30, 2024'
            },
            {
                'name': 'State Government Scholarship',
                'amount': '₹25,000/year',
                'eligibility': 'Family income < ₹6 Lakhs',
                'deadline': 'July 15, 2024'
            },
            {
                'name': 'Merit-cum-Means Scholarship',
                'amount': 'Full tuition waiver',
                'eligibility': '90%+ marks + Income criteria',
                'deadline': 'August 1, 2024'
            }
        ]
        
        for scholarship in scholarships:
            with st.expander(f"💰 {scholarship['name']} - {scholarship['amount']}"):
                st.markdown(f"**Amount:** {scholarship['amount']}")
                st.markdown(f"**Eligibility:** {scholarship['eligibility']}")
                st.markdown(f"**Deadline:** {scholarship['deadline']}")
                st.button("Apply Now", key=f"apply_{scholarship['name']}")
