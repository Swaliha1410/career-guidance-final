"""
Admin Management System
Handles admin authentication and admin panel operations
"""

import json
import os
import hashlib
from datetime import datetime
from typing import Optional, Dict, Tuple, List


class AdminManager:
    """Manages admin authentication and operations"""
    
    def __init__(self, 
                 admin_file: str = "admins.json",
                 notifications_file: str = "notifications.txt",
                 exams_file: str = "exams.txt"):
        self.admin_file = admin_file
        self.notifications_file = notifications_file
        self.exams_file = exams_file
        self.admins = self._load_admins()
        self._initialize_files()
    
    def _initialize_files(self):
        """Create files if they don't exist"""
        if not os.path.exists(self.notifications_file):
            with open(self.notifications_file, 'w') as f:
                f.write("")
        
        if not os.path.exists(self.exams_file):
            with open(self.exams_file, 'w') as f:
                f.write("")
    
    def _load_admins(self) -> Dict:
        """Load admins from JSON file"""
        if os.path.exists(self.admin_file):
            try:
                with open(self.admin_file, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return self._create_default_admin()
        return self._create_default_admin()
    
    def _create_default_admin(self) -> Dict:
        """Create default admin account"""
        default_admin = {
            "admin": {
                "password_hash": self._hash_password("admin123"),
                "full_name": "System Administrator",
                "email": "admin@careerguidance.com",
                "created_at": datetime.now().isoformat()
            }
        }
        self._save_admins(default_admin)
        return default_admin
    
    def _save_admins(self, admins: Dict):
        """Save admins to JSON file"""
        with open(self.admin_file, 'w') as f:
            json.dump(admins, f, indent=4)
    
    def _hash_password(self, password: str) -> str:
        """Hash password"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def login(self, username: str, password: str) -> Tuple[bool, Optional[Dict], str]:
        """
        Authenticate admin login
        
        Returns:
            (success: bool, admin_data: Dict or None, message: str)
        """
        if not username or not password:
            return False, None, "Please fill in all fields!"
        
        if username not in self.admins:
            return False, None, "Admin account not found!"
        
        admin = self.admins[username]
        password_hash = self._hash_password(password)
        
        if admin['password_hash'] != password_hash:
            return False, None, "Incorrect password!"
        
        return True, admin, "Login successful!"
    
    # ========== NOTIFICATION MANAGEMENT ==========
    
    def send_notification(self, target: str, message: str) -> Tuple[bool, str]:
        """
        Send notification to target audience
        
        Args:
            target: "Students", "Parents", or "Both"
            message: Notification message
        
        Returns:
            (success: bool, message: str)
        """
        if not message.strip():
            return False, "Message cannot be empty!"
        
        if target not in ["Students", "Parents", "Both"]:
            return False, "Invalid target selected!"
        
        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            notification_line = f"{target}|{message}|{timestamp}\n"
            
            with open(self.notifications_file, 'a', encoding='utf-8') as f:
                f.write(notification_line)
            
            return True, f"Notification sent to {target} successfully!"
        except Exception as e:
            return False, f"Error sending notification: {str(e)}"
    
    def get_all_notifications(self) -> List[Dict]:
        """Get all notifications"""
        notifications = []
        
        if not os.path.exists(self.notifications_file):
            return notifications
        
        try:
            with open(self.notifications_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            
            for line in lines:
                line = line.strip()
                if line:
                    parts = line.split('|')
                    if len(parts) == 3:
                        notifications.append({
                            'target': parts[0],
                            'message': parts[1],
                            'date': parts[2]
                        })
        except Exception as e:
            print(f"Error reading notifications: {e}")
        
        return notifications
    
    def get_notifications_for_role(self, role: str) -> List[Dict]:
        """
        Get notifications for specific role
        
        Args:
            role: "Students" or "Parents"
        
        Returns:
            List of notifications
        """
        all_notifications = self.get_all_notifications()
        filtered = []
        
        for notif in all_notifications:
            if notif['target'] == role or notif['target'] == "Both":
                filtered.append(notif)
        
        return filtered
    
    def delete_notification(self, index: int) -> Tuple[bool, str]:
        """Delete a notification by index"""
        try:
            notifications = self.get_all_notifications()
            
            if 0 <= index < len(notifications):
                notifications.pop(index)
                
                # Rewrite file
                with open(self.notifications_file, 'w', encoding='utf-8') as f:
                    for notif in notifications:
                        line = f"{notif['target']}|{notif['message']}|{notif['date']}\n"
                        f.write(line)
                
                return True, "Notification deleted successfully!"
            else:
                return False, "Invalid notification index!"
        except Exception as e:
            return False, f"Error deleting notification: {str(e)}"
    
    # ========== EXAM MANAGEMENT ==========
    
    def add_exam(self, exam_name: str, exam_date: str, registration_deadline: str) -> Tuple[bool, str]:
        """
        Add new exam
        
        Args:
            exam_name: Name of the exam
            exam_date: Date of the exam
            registration_deadline: Registration deadline
        
        Returns:
            (success: bool, message: str)
        """
        if not all([exam_name.strip(), exam_date, registration_deadline]):
            return False, "All fields are required!"
        
        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            exam_line = f"{exam_name}|{exam_date}|{registration_deadline}|{timestamp}\n"
            
            with open(self.exams_file, 'a', encoding='utf-8') as f:
                f.write(exam_line)
            
            return True, f"Exam '{exam_name}' added successfully!"
        except Exception as e:
            return False, f"Error adding exam: {str(e)}"
    
    def get_all_exams(self) -> List[Dict]:
        """Get all exams"""
        exams = []
        
        if not os.path.exists(self.exams_file):
            return exams
        
        try:
            with open(self.exams_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            
            for line in lines:
                line = line.strip()
                if line:
                    parts = line.split('|')
                    if len(parts) >= 3:
                        exams.append({
                            'name': parts[0],
                            'exam_date': parts[1],
                            'registration_deadline': parts[2],
                            'added_on': parts[3] if len(parts) > 3 else 'N/A'
                        })
        except Exception as e:
            print(f"Error reading exams: {e}")
        
        return exams
    
    def delete_exam(self, index: int) -> Tuple[bool, str]:
        """Delete an exam by index"""
        try:
            exams = self.get_all_exams()
            
            if 0 <= index < len(exams):
                deleted_exam = exams.pop(index)
                
                # Rewrite file
                with open(self.exams_file, 'w', encoding='utf-8') as f:
                    for exam in exams:
                        line = f"{exam['name']}|{exam['exam_date']}|{exam['registration_deadline']}|{exam['added_on']}\n"
                        f.write(line)
                
                return True, f"Exam '{deleted_exam['name']}' deleted successfully!"
            else:
                return False, "Invalid exam index!"
        except Exception as e:
            return False, f"Error deleting exam: {str(e)}"
    
    def update_exam(self, index: int, exam_name: str, exam_date: str, registration_deadline: str) -> Tuple[bool, str]:
        """Update an exam"""
        try:
            exams = self.get_all_exams()
            
            if 0 <= index < len(exams):
                exams[index]['name'] = exam_name
                exams[index]['exam_date'] = exam_date
                exams[index]['registration_deadline'] = registration_deadline
                
                # Rewrite file
                with open(self.exams_file, 'w', encoding='utf-8') as f:
                    for exam in exams:
                        line = f"{exam['name']}|{exam['exam_date']}|{exam['registration_deadline']}|{exam['added_on']}\n"
                        f.write(line)
                
                return True, f"Exam '{exam_name}' updated successfully!"
            else:
                return False, "Invalid exam index!"
        except Exception as e:
            return False, f"Error updating exam: {str(e)}"
    
    # ========== STATISTICS ==========
    
    def get_statistics(self) -> Dict:
        """Get admin dashboard statistics"""
        try:
            # Count users
            from auth_manager import AuthManager
            from parent_auth_manager import ParentAuthManager
            
            auth_mgr = AuthManager()
            parent_mgr = ParentAuthManager()
            
            student_count = len(auth_mgr.get_all_users())
            parent_count = len(parent_mgr.get_all_parents())
            notification_count = len(self.get_all_notifications())
            exam_count = len(self.get_all_exams())
            
            return {
                'students': student_count,
                'parents': parent_count,
                'notifications': notification_count,
                'exams': exam_count
            }
        except Exception as e:
            print(f"Error getting statistics: {e}")
            return {
                'students': 0,
                'parents': 0,
                'notifications': 0,
                'exams': 0
            }
