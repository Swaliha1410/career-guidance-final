"""
Parent Mode Models - Observer Pattern Implementation
Demonstrates: Inheritance, Observer Pattern, Encapsulation
"""

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Dict, List, Optional
import json


class Observer(ABC):
    """Abstract Observer for Observer Pattern"""
    
    @abstractmethod
    def update(self, subject, event_type: str, data: Dict):
        """Called when observed subject changes"""
        pass


class Subject:
    """Subject class for Observer Pattern"""
    
    def __init__(self):
        self._observers: List[Observer] = []
    
    def attach(self, observer: Observer):
        """Attach an observer"""
        if observer not in self._observers:
            self._observers.append(observer)
    
    def detach(self, observer: Observer):
        """Detach an observer"""
        if observer in self._observers:
            self._observers.remove(observer)
    
    def notify(self, event_type: str, data: Dict):
        """Notify all observers of a change"""
        for observer in self._observers:
            observer.update(self, event_type, data)


class Parent(Observer):
    """Parent class - Observer of Student activities"""
    
    def __init__(self, username: str, password_hash: str, email: str, 
                 full_name: str, phone: str):
        self.__username = username
        self.__password_hash = password_hash
        self.__email = email
        self.__full_name = full_name
        self.__phone = phone
        self.__linked_students: List[str] = []  # List of student usernames
        self.__notifications: List[Dict] = []
        self.__max_education_budget = 0  # In lakhs
        self.__parent_suggested_careers: Dict[str, Dict] = {}  # {student_username: career_data}
        self.__created_at = datetime.now()
    
    # Observer Pattern Implementation
    def update(self, subject, event_type: str, data: Dict):
        """Receive notifications from Student (Subject)"""
        notification = {
            'timestamp': datetime.now().isoformat(),
            'event_type': event_type,
            'student': data.get('student_username'),
            'message': self._generate_notification_message(event_type, data),
            'data': data,
            'read': False
        }
        self.__notifications.append(notification)
    
    def _generate_notification_message(self, event_type: str, data: Dict) -> str:
        """Generate human-readable notification message"""
        student_name = data.get('student_name', 'Your child')
        
        if event_type == 'assessment_completed':
            return f"🎉 {student_name} completed the career assessment!"
        elif event_type == 'milestone_completed':
            milestone = data.get('milestone_title', 'a milestone')
            return f"✅ {student_name} completed: {milestone}"
        elif event_type == 'skill_updated':
            skill = data.get('skill_name', 'a skill')
            return f"📚 {student_name} improved in: {skill}"
        elif event_type == 'recommendation_generated':
            career = data.get('primary_career', 'a career path')
            return f"🎯 New recommendation for {student_name}: {career}"
        else:
            return f"📢 Update from {student_name}"
    
    # Getters (Encapsulation)
    def get_username(self) -> str:
        return self.__username
    
    def get_email(self) -> str:
        return self.__email
    
    def get_full_name(self) -> str:
        return self.__full_name
    
    def get_phone(self) -> str:
        return self.__phone
    
    def get_linked_students(self) -> List[str]:
        return self.__linked_students.copy()
    
    def get_notifications(self, unread_only: bool = False) -> List[Dict]:
        """Get notifications, optionally filter for unread"""
        if unread_only:
            return [n for n in self.__notifications if not n['read']]
        return self.__notifications.copy()
    
    def get_unread_count(self) -> int:
        """Get count of unread notifications"""
        return len([n for n in self.__notifications if not n['read']])
    
    def mark_notification_read(self, index: int):
        """Mark a notification as read"""
        if 0 <= index < len(self.__notifications):
            self.__notifications[index]['read'] = True
    
    def mark_all_read(self):
        """Mark all notifications as read"""
        for notification in self.__notifications:
            notification['read'] = True
    
    # Student Linking
    def link_student(self, student_username: str):
        """Link a student to this parent account"""
        if student_username not in self.__linked_students:
            self.__linked_students.append(student_username)
    
    def unlink_student(self, student_username: str):
        """Unlink a student from this parent account"""
        if student_username in self.__linked_students:
            self.__linked_students.remove(student_username)
    
    def is_student_linked(self, student_username: str) -> bool:
        """Check if a student is linked to this parent"""
        return student_username in self.__linked_students
    
    # Financial ROI Features
    def set_education_budget(self, budget_lakhs: float):
        """Set maximum education budget in lakhs"""
        self.__max_education_budget = budget_lakhs
    
    def get_education_budget(self) -> float:
        """Get maximum education budget"""
        return self.__max_education_budget
    
    def filter_colleges_by_budget(self, colleges: List[Dict]) -> List[Dict]:
        """Filter colleges that fit within budget"""
        if self.__max_education_budget <= 0:
            return colleges
        
        affordable_colleges = []
        for college in colleges:
            # Extract fee amount from string like "₹2-4 Lakhs/year"
            fees_str = college.get('fees', '₹0')
            try:
                # Extract first number from fees string
                import re
                numbers = re.findall(r'\d+\.?\d*', fees_str)
                if numbers:
                    max_fee = float(numbers[-1])  # Take the higher end
                    if max_fee <= self.__max_education_budget:
                        affordable_colleges.append(college)
            except:
                affordable_colleges.append(college)  # Include if can't parse
        
        return affordable_colleges
    
    # Parent Career Suggestions
    def set_suggested_career(self, student_username: str, career_data: Dict):
        """Set parent's suggested career for a student"""
        self.__parent_suggested_careers[student_username] = {
            'career_name': career_data.get('career_name'),
            'reason': career_data.get('reason'),
            'stability_score': career_data.get('stability_score', 0),
            'avg_salary': career_data.get('avg_salary'),
            'job_security': career_data.get('job_security'),
            'suggested_at': datetime.now().isoformat()
        }
    
    def get_suggested_career(self, student_username: str) -> Optional[Dict]:
        """Get parent's suggested career for a student"""
        return self.__parent_suggested_careers.get(student_username)
    
    def has_suggested_career(self, student_username: str) -> bool:
        """Check if parent has suggested a career for student"""
        return student_username in self.__parent_suggested_careers
    
    # Data Persistence
    def to_dict(self) -> Dict:
        """Convert parent data to dictionary for storage"""
        return {
            'username': self.__username,
            'password_hash': self.__password_hash,
            'email': self.__email,
            'full_name': self.__full_name,
            'phone': self.__phone,
            'linked_students': self.__linked_students,
            'notifications': self.__notifications,
            'max_education_budget': self.__max_education_budget,
            'parent_suggested_careers': self.__parent_suggested_careers,
            'created_at': self.__created_at.isoformat()
        }
    
    @staticmethod
    def from_dict(data: Dict) -> 'Parent':
        """Create Parent object from dictionary"""
        parent = Parent(
            username=data['username'],
            password_hash=data['password_hash'],
            email=data['email'],
            full_name=data['full_name'],
            phone=data.get('phone', '')
        )
        parent._Parent__linked_students = data.get('linked_students', [])
        parent._Parent__notifications = data.get('notifications', [])
        parent._Parent__max_education_budget = data.get('max_education_budget', 0)
        parent._Parent__parent_suggested_careers = data.get('parent_suggested_careers', {})
        return parent


class StudentWithObserver(Subject):
    """Extended Student class with Observer Pattern support"""
    
    def __init__(self, student_obj):
        """Wrap existing Student object with Observer capabilities"""
        super().__init__()
        self._student = student_obj
        self.__quiz_answers_private = {}  # Private - not accessible to parents
    
    # Delegate all Student methods
    def __getattr__(self, name):
        """Delegate attribute access to wrapped Student object"""
        return getattr(self._student, name)
    
    # Private quiz answers (Encapsulation)
    def set_quiz_answers(self, answers: Dict):
        """Store private quiz answers - not accessible to parents"""
        self.__quiz_answers_private = answers
    
    def get_quiz_answers(self) -> Dict:
        """Get quiz answers - only accessible by student"""
        return self.__quiz_answers_private.copy()
    
    # Public aptitude summary (accessible to parents)
    def get_aptitude_summary(self) -> Dict:
        """Get public aptitude summary - accessible to parents"""
        results = self._student.get_assessment_results()
        recommendations = self._student.get_recommendations()
        
        if not results or not recommendations:
            return {}
        
        primary_rec = recommendations[0] if recommendations else {}
        
        return {
            'student_name': self._student.get_full_name(),
            'academic_level': self._student.get_academic_level(),
            'assessment_completed': self._student.is_profile_completed(),
            'top_scores': results,
            'primary_recommendation': primary_rec.get('stream') or primary_rec.get('field'),
            'confidence_score': primary_rec.get('confidence_score', 0),
            'recommended_careers': [
                rec.get('stream') or rec.get('field') 
                for rec in recommendations[:3]
            ],
            'skills_summary': self._get_skills_summary(),
            'completion_date': datetime.now().isoformat()
        }
    
    def _get_skills_summary(self) -> Dict:
        """Get summary of student's skills"""
        skill_profile = self._student.get_skill_profile()
        skills = skill_profile.get_skills()
        
        # Categorize skills
        strong_skills = [s for s, level in skills.items() if level >= 70]
        developing_skills = [s for s, level in skills.items() if 50 <= level < 70]
        needs_improvement = [s for s, level in skills.items() if level < 50]
        
        return {
            'strong_skills': strong_skills,
            'developing_skills': developing_skills,
            'needs_improvement': needs_improvement,
            'average_proficiency': sum(skills.values()) / len(skills) if skills else 0
        }
    
    # Notify observers on important events
    def complete_assessment(self, results: Dict, recommendations: List[Dict]):
        """Complete assessment and notify observers"""
        self._student.set_assessment_results(results)
        self._student.set_recommendations(recommendations)
        
        # Notify parents
        self.notify('assessment_completed', {
            'student_username': self._student.get_username(),
            'student_name': self._student.get_full_name(),
            'primary_career': recommendations[0].get('stream') or recommendations[0].get('field') if recommendations else 'N/A',
            'confidence_score': recommendations[0].get('confidence_score', 0) if recommendations else 0
        })
    
    def complete_milestone(self, milestone_id: str, milestone_title: str):
        """Complete milestone and notify observers"""
        success = self._student.update_milestone_progress(milestone_id)
        
        if success:
            self.notify('milestone_completed', {
                'student_username': self._student.get_username(),
                'student_name': self._student.get_full_name(),
                'milestone_id': milestone_id,
                'milestone_title': milestone_title
            })
    
    def update_skill(self, skill_name: str, proficiency: int):
        """Update skill and notify observers"""
        success = self._student.update_learned_skill(skill_name, proficiency)
        
        if success:
            self.notify('skill_updated', {
                'student_username': self._student.get_username(),
                'student_name': self._student.get_full_name(),
                'skill_name': skill_name,
                'proficiency': proficiency
            })


class CareerComparison:
    """Bridge View - Compare Student vs Parent career preferences"""
    
    @staticmethod
    def create_comparison(student_career: Dict, parent_career: Dict) -> Dict:
        """Create side-by-side comparison"""
        return {
            'student_preference': {
                'career': student_career.get('career_name', 'N/A'),
                'confidence': student_career.get('confidence_score', 0),
                'interest_based': True,
                'avg_salary': student_career.get('avg_salary', 'N/A'),
                'growth_prospects': student_career.get('growth_prospects', 'N/A')
            },
            'parent_suggestion': {
                'career': parent_career.get('career_name', 'N/A'),
                'stability_score': parent_career.get('stability_score', 0),
                'reason': parent_career.get('reason', 'N/A'),
                'avg_salary': parent_career.get('avg_salary', 'N/A'),
                'job_security': parent_career.get('job_security', 'High')
            },
            'comparison_metrics': CareerComparison._calculate_metrics(student_career, parent_career)
        }
    
    @staticmethod
    def _calculate_metrics(student_career: Dict, parent_career: Dict) -> Dict:
        """Calculate comparison metrics"""
        # Extract salary numbers for comparison
        def extract_salary(salary_str):
            if not salary_str or salary_str == 'N/A':
                return 0
            import re
            numbers = re.findall(r'\d+', str(salary_str))
            return int(numbers[0]) if numbers else 0
        
        student_salary = extract_salary(student_career.get('avg_salary', '0'))
        parent_salary = extract_salary(parent_career.get('avg_salary', '0'))
        
        return {
            'salary_difference': abs(student_salary - parent_salary),
            'alignment_score': CareerComparison._calculate_alignment(student_career, parent_career),
            'compromise_possible': student_salary >= parent_salary * 0.7,  # Within 30%
            'recommendation': CareerComparison._generate_recommendation(student_career, parent_career)
        }
    
    @staticmethod
    def _calculate_alignment(student_career: Dict, parent_career: Dict) -> int:
        """Calculate alignment score (0-100)"""
        score = 50  # Base score
        
        # Check if careers are similar
        student_name = student_career.get('career_name', '').lower()
        parent_name = parent_career.get('career_name', '').lower()
        
        if student_name == parent_name:
            score = 100
        elif any(word in parent_name for word in student_name.split()):
            score = 75
        
        return score
    
    @staticmethod
    def _generate_recommendation(student_career: Dict, parent_career: Dict) -> str:
        """Generate recommendation for resolving differences"""
        alignment = CareerComparison._calculate_alignment(student_career, parent_career)
        
        if alignment >= 75:
            return "✅ Great alignment! Both preferences are similar."
        elif alignment >= 50:
            return "⚠️ Moderate alignment. Consider exploring hybrid options."
        else:
            return "❌ Low alignment. Family discussion recommended to find middle ground."
