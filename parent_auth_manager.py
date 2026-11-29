"""
Parent Authentication and Management System
Handles parent registration, login, and student linking
"""

import json
import os
import hashlib
from typing import Optional, Dict, Tuple
from parent_models import Parent
from validators import validate_email, validate_password, is_non_empty_fields


class ParentAuthManager:
    """Manages parent authentication and student linking"""
    
    def __init__(self, data_file: str = "parents.json"):
        self.data_file = data_file
        self.parents = self._load_parents()
    
    def _load_parents(self) -> Dict:
        """Load parents from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    # Convert dict data to Parent objects
                    parents = {}
                    for username, parent_data in data.items():
                        parents[username] = Parent.from_dict(parent_data)
                    return parents
            except json.JSONDecodeError:
                return {}
        return {}
    
    def _save_parents(self):
        """Save parents to JSON file"""
        data = {}
        for username, parent in self.parents.items():
            data[username] = parent.to_dict()
        
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=4)
    
    def _hash_password(self, password: str) -> str:
        """Hash password"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_parent(self, username: str, password: str, email: str,
                       full_name: str, phone: str, 
                       student_username: str = None) -> Tuple[bool, str]:
        """
        Register a new parent account
        
        Args:
            username: Parent's username
            password: Parent's password
            email: Parent's email
            full_name: Parent's full name
            phone: Parent's phone number
            student_username: Optional - link to student during registration
        
        Returns:
            (success: bool, message: str)
        """
        # Validate inputs
        ok, msg = is_non_empty_fields({
            "username": username,
            "password": password,
            "email": email,
            "full_name": full_name,
            "phone": phone
        })
        if not ok:
            return False, msg
        
        # Validate password
        ok, msg = validate_password(password)
        if not ok:
            return False, msg
        
        # Validate email
        ok, msg = validate_email(email)
        if not ok:
            return False, msg
        
        # Check if username exists
        if username in self.parents:
            return False, "Username already exists. Please choose a different username."
        
        # Check if email exists
        if self.email_exists(email):
            return False, "Email already registered. Please use a different email."
        
        # Create parent object
        password_hash = self._hash_password(password)
        parent = Parent(username, password_hash, email, full_name, phone)
        
        # Link student if provided
        if student_username:
            parent.link_student(student_username)
        
        # Store parent
        self.parents[username] = parent
        self._save_parents()
        
        return True, "Parent account created successfully!"
    
    def login(self, username: str, password: str) -> Tuple[bool, Optional[Parent], str]:
        """
        Authenticate parent login
        
        Returns:
            (success: bool, parent: Parent or None, message: str)
        """
        # Validate inputs
        ok, msg = is_non_empty_fields({"username": username, "password": password})
        if not ok:
            return False, None, msg
        
        # Check if parent exists
        if username not in self.parents:
            return False, None, "Parent account not found. Please register first."
        
        parent = self.parents[username]
        password_hash = self._hash_password(password)
        
        # Verify password
        if parent._Parent__password_hash != password_hash:
            return False, None, "Incorrect password!"
        
        return True, parent, "Login successful!"
    
    def link_student_to_parent(self, parent_username: str, student_username: str,
                              verification_code: str = None) -> Tuple[bool, str]:
        """
        Link a student to a parent account
        
        Args:
            parent_username: Parent's username
            student_username: Student's username to link
            verification_code: Optional verification code for security
        
        Returns:
            (success: bool, message: str)
        """
        if parent_username not in self.parents:
            return False, "Parent account not found."
        
        parent = self.parents[parent_username]
        
        # Check if already linked
        if parent.is_student_linked(student_username):
            return False, "Student is already linked to this parent account."
        
        # Link student
        parent.link_student(student_username)
        self._save_parents()
        
        return True, f"Student '{student_username}' successfully linked to parent account!"
    
    def unlink_student_from_parent(self, parent_username: str, 
                                   student_username: str) -> Tuple[bool, str]:
        """Unlink a student from parent account"""
        if parent_username not in self.parents:
            return False, "Parent account not found."
        
        parent = self.parents[parent_username]
        
        if not parent.is_student_linked(student_username):
            return False, "Student is not linked to this parent account."
        
        parent.unlink_student(student_username)
        self._save_parents()
        
        return True, f"Student '{student_username}' unlinked from parent account."
    
    def get_parent(self, username: str) -> Optional[Parent]:
        """Get parent object by username - always reload from file to get latest state"""
        # Reload parents from file to ensure we have the latest data
        self.parents = self._load_parents()
        return self.parents.get(username)
    
    def update_parent_budget(self, parent_username: str, budget: float) -> bool:
        """Update parent's education budget"""
        if parent_username in self.parents:
            parent = self.parents[parent_username]
            parent.set_education_budget(budget)
            self._save_parents()
            return True
        return False
    
    def update_parent_suggestion(self, parent_username: str, 
                                student_username: str, 
                                career_data: Dict) -> bool:
        """Update parent's career suggestion for student"""
        if parent_username in self.parents:
            parent = self.parents[parent_username]
            parent.set_suggested_career(student_username, career_data)
            self._save_parents()
            return True
        return False
    
    def username_exists(self, username: str) -> bool:
        """Check if username exists"""
        return username in self.parents
    
    def email_exists(self, email: str) -> bool:
        """Check if email exists"""
        return any(parent.get_email() == email for parent in self.parents.values())
    
    def get_all_parents(self) -> Dict[str, Parent]:
        """Get all parent accounts"""
        return self.parents.copy()
