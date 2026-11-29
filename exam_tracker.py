"""
Exam and Deadline Tracker for Career Guidance Application
Manages entrance exams, deadlines, and exam-related information
"""

import json
import os
from typing import List, Dict, Optional
from datetime import datetime, timedelta
from enum import Enum


class ExamImportance(Enum):
    """Importance levels for exams"""
    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class Exam:
    """Represents a single entrance exam"""

    def __init__(self, exam_data: Dict):
        """
        Initialize exam from data dictionary

        Expected keys in exam_data:
        - id, name, exam_type, relevant_for, stream_specific
        - exam_dates, application_deadline, eligibility
        - fees, exam_pattern, preparation_timeline
        """
        self.__data = exam_data
        self.__registered = False

    def get_id(self) -> str:
        return self.__data.get('id')

    def get_name(self) -> str:
        return self.__data.get('name')

    def get_exam_type(self) -> str:
        return self.__data.get('exam_type')

    def get_exam_dates(self) -> List[str]:
        return self.__data.get('exam_dates', [])

    def get_application_deadline(self) -> str:
        return self.__data.get('application_deadline')

    def get_eligibility(self) -> str:
        return self.__data.get('eligibility')

    def get_fees(self) -> str:
        return self.__data.get('fees')

    def get_exam_pattern(self) -> str:
        return self.__data.get('exam_pattern')

    def get_preparation_timeline(self) -> str:
        return self.__data.get('preparation_timeline')

    def get_difficulty_level(self) -> str:
        return self.__data.get('difficulty_level', 'Medium')

    def get_registration_url(self) -> str:
        return self.__data.get('registration_url')

    def get_relevant_for(self) -> List[str]:
        """Get academic levels this exam is relevant for"""
        return self.__data.get('relevant_for', [])

    def get_stream_specific(self) -> List[str]:
        """Get streams this exam is specific to"""
        return self.__data.get('stream_specific', [])

    def get_field_specific(self) -> List[str]:
        """Get career fields this exam is specific to"""
        return self.__data.get('field_specific', [])

    def is_relevant_for_stream(self, stream: str) -> bool:
        """Check if exam is relevant for given stream"""
        stream_specific = self.get_stream_specific()
        return not stream_specific or stream in stream_specific

    def is_relevant_for_field(self, field: str) -> bool:
        """Check if exam is relevant for given field"""
        field_specific = self.get_field_specific()
        return not field_specific or field in field_specific

    def days_until_deadline(self) -> Optional[int]:
        """Calculate days until application deadline"""
        deadline_str = self.get_application_deadline()
        if not deadline_str:
            return None

        try:
            deadline = datetime.strptime(deadline_str, '%B %d, %Y')
            delta = deadline - datetime.now()
            return max(0, delta.days)
        except ValueError:
            return None

    def is_deadline_urgent(self, days_threshold: int = 30) -> bool:
        """Check if deadline is urgent (within threshold days)"""
        days = self.days_until_deadline()
        return days is not None and days <= days_threshold

    def to_dict(self) -> Dict:
        """Get exam data as dictionary"""
        return self.__data.copy()


class ExamDeadlineManager:
    """Manages exam data and filtering"""

    def __init__(self, data_file: str = "exam_data.json"):
        self.data_file = data_file
        self.exams: List[Exam] = []
        self._load_exams()

    def _load_exams(self):
        """Load exams from JSON file"""
        if not os.path.exists(self.data_file):
            # If file doesn't exist, use default exams
            self._initialize_default_exams()
            return

        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
                for exam_data in data.get('exams', []):
                    self.exams.append(Exam(exam_data))
        except (json.JSONDecodeError, FileNotFoundError):
            self._initialize_default_exams()

    def _initialize_default_exams(self):
        """Initialize with default exams if file not found"""
        default_exams = [
            {
                "id": "jee_main",
                "name": "JEE Main",
                "exam_type": "Engineering Entrance",
                "relevant_for": ["12th"],
                "stream_specific": ["Science"],
                "field_specific": ["Engineering & Technology"],
                "exam_dates": ["January 2024", "April 2024"],
                "application_deadline": "December 20, 2023",
                "eligibility": "Passed 12th with Mathematics and Physics",
                "fees": "₹650",
                "exam_pattern": "Computer-based Test, 3 hours, 90 questions (MCQ + Numerical)",
                "registration_url": "https://jeemain.nta.ac.in",
                "preparation_timeline": "8-12 months",
                "difficulty_level": "Hard"
            },
            {
                "id": "neet",
                "name": "NEET UG",
                "exam_type": "Medical Entrance",
                "relevant_for": ["12th"],
                "stream_specific": ["Science"],
                "field_specific": ["Medical & Healthcare"],
                "exam_dates": ["May 2024"],
                "application_deadline": "March 31, 2024",
                "eligibility": "Passed 12th with Physics, Chemistry, Biology",
                "fees": "₹1,500",
                "exam_pattern": "Offline Test, 3 hours, 180 MCQs (Physics, Chemistry, Biology)",
                "registration_url": "https://neet.nta.ac.in",
                "preparation_timeline": "10-12 months",
                "difficulty_level": "Hard"
            },
        ]

        for exam_data in default_exams:
            self.exams.append(Exam(exam_data))

    def get_relevant_exams(self, academic_level: str,
                          stream: str = None,
                          field: str = None) -> List[Exam]:
        """
        Get exams relevant for a student

        Args:
            academic_level: "10th" or "12th"
            stream: "Science", "Commerce", "Arts" (for 10th)
            field: Career field (for 12th)

        Returns:
            List of relevant exams
        """
        relevant = []

        for exam in self.exams:
            # Check academic level relevance
            if academic_level not in exam.get_relevant_for():
                continue

            # Check stream relevance (if provided)
            if stream and not exam.is_relevant_for_stream(stream):
                continue

            # Check field relevance (if provided)
            if field and not exam.is_relevant_for_field(field):
                continue

            relevant.append(exam)

        return relevant

    def get_urgent_deadlines(self, academic_level: str,
                            days_threshold: int = 30,
                            stream: str = None,
                            field: str = None) -> List[Exam]:
        """Get exams with urgent deadlines"""
        relevant = self.get_relevant_exams(academic_level, stream, field)
        urgent = [exam for exam in relevant if exam.is_deadline_urgent(days_threshold)]

        # Sort by days until deadline
        urgent.sort(key=lambda x: x.days_until_deadline() or float('inf'))

        return urgent

    def get_exams_by_deadline(self, academic_level: str,
                             stream: str = None,
                             field: str = None) -> List[Exam]:
        """Get exams sorted by application deadline (urgent first)"""
        relevant = self.get_relevant_exams(academic_level, stream, field)

        # Sort by days until deadline (least days first = most urgent)
        relevant.sort(key=lambda x: x.days_until_deadline() or float('inf'))

        return relevant

    def get_exams_by_type(self, exam_type: str) -> List[Exam]:
        """Get all exams of a specific type"""
        return [exam for exam in self.exams if exam.get_exam_type() == exam_type]

    def add_exam(self, exam_data: Dict) -> Exam:
        """Add a new exam"""
        exam = Exam(exam_data)
        self.exams.append(exam)
        self._save_exams()
        return exam

    def update_exam(self, exam_id: str, updates: Dict) -> Optional[Exam]:
        """Update an existing exam"""
        for exam in self.exams:
            if exam.get_id() == exam_id:
                exam._Exam__data.update(updates)
                self._save_exams()
                return exam
        return None

    def remove_exam(self, exam_id: str) -> bool:
        """Remove an exam"""
        for i, exam in enumerate(self.exams):
            if exam.get_id() == exam_id:
                self.exams.pop(i)
                self._save_exams()
                return True
        return False

    def _save_exams(self):
        """Save exams back to JSON file"""
        try:
            exam_data = {
                'exams': [exam.to_dict() for exam in self.exams],
                'last_updated': datetime.now().isoformat()
            }
            with open(self.data_file, 'w') as f:
                json.dump(exam_data, f, indent=2)
        except Exception as e:
            print(f"Error saving exams: {e}")

    def get_exam_by_name(self, exam_name: str) -> Optional[Exam]:
        """Get exam by name"""
        for exam in self.exams:
            if exam.get_name().lower() == exam_name.lower():
                return exam
        return None

    def get_exam_by_id(self, exam_id: str) -> Optional[Exam]:
        """Get exam by ID"""
        for exam in self.exams:
            if exam.get_id() == exam_id:
                return exam
        return None

    def get_statistics(self) -> Dict:
        """Get statistics about exams"""
        return {
            'total_exams': len(self.exams),
            'exam_types': list(set(exam.get_exam_type() for exam in self.exams)),
            'upcoming_deadlines': len([e for e in self.exams if e.is_deadline_urgent(60)])
        }

    def generate_exam_summary(self, exam: Exam) -> str:
        """Generate a text summary of exam information"""
        summary = []
        summary.append(f"📋 **{exam.get_name()}**")
        summary.append(f"Type: {exam.get_exam_type()}")
        summary.append(f"\n**Deadline:** {exam.get_application_deadline()}")

        days = exam.days_until_deadline()
        if days is not None:
            if days <= 7:
                summary.append(f"⚠️ *Only {days} days left!*")
            elif days <= 30:
                summary.append(f"⏰ *{days} days left*")

        summary.append(f"\n**Eligibility:** {exam.get_eligibility()}")
        summary.append(f"**Application Fee:** {exam.get_fees()}")
        summary.append(f"**Exam Pattern:** {exam.get_exam_pattern()}")
        summary.append(f"**Preparation Time:** {exam.get_preparation_timeline()}")
        summary.append(f"**Difficulty Level:** {exam.get_difficulty_level()}")

        return "\n".join(summary)
