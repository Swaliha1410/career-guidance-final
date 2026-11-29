"""
Skill Analysis System for Career Guidance Application
Demonstrates OOP principles: Encapsulation, Inheritance, Polymorphism
"""

from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta


class SkillProfile:
    """Encapsulates student's current skills and proficiency levels"""

    # Predefined skill sets based on academic level
    TENTH_GRADE_SKILLS = {
        'Mathematics': 50,
        'Physics': 50,
        'Chemistry': 50,
        'Biology': 50,
        'English': 60,
        'Problem Solving': 50,
        'Critical Thinking': 50,
        'Communication': 60,
        'Time Management': 50,
        'Digital Literacy': 60,
        'Programming/Coding': 30,
        'Leadership': 40,
        'Teamwork': 50,
        'Creativity': 50,
        'Research Skills': 40,
        'Writing Skills': 50,
        'Empathy': 60,
        'Financial Literacy': 30,
        'Analytical Thinking': 45,
        'Technical Aptitude': 40,
        'Visual Design': 30,
        'Attention to Detail': 50,
        'Argument Analysis': 40
    }

    TWELFTH_GRADE_SKILLS = {
        'Advanced Mathematics': 60,
        'Physics': 60,
        'Chemistry': 60,
        'Biology': 60,
        'English': 70,
        'Problem Solving': 60,
        'Critical Thinking': 60,
        'Communication': 70,
        'Research Skills': 50,
        'Analytical Thinking': 60,
        'Technical Aptitude': 50,
        'Leadership': 50,
        'Teamwork': 60,
        'Digital Literacy': 70,
        'Programming/Coding': 40,
        'Time Management': 60,
        'Creativity': 55,
        'Writing Skills': 60,
        'Empathy': 65,
        'Financial Literacy': 40,
        'Visual Design': 35,
        'Attention to Detail': 55,
        'Argument Analysis': 50
    }

    def __init__(self, student_id: str, academic_level: str):
        """Initialize skill profile with predefined skills"""
        self.__student_id = student_id
        self.__academic_level = academic_level

        # Set initial skills based on academic level
        if academic_level == "10th":
            self.__skills = self.TENTH_GRADE_SKILLS.copy()
        else:  # 12th
            self.__skills = self.TWELFTH_GRADE_SKILLS.copy()

        self.__created_at = datetime.now()
        self.__last_updated = datetime.now()

    def get_skills(self) -> Dict[str, int]:
        """Get all skills with proficiency levels (0-100)"""
        return self.__skills.copy()

    def get_skill_level(self, skill_name: str) -> Optional[int]:
        """Get proficiency level for a specific skill"""
        return self.__skills.get(skill_name)

    def update_skill(self, skill_name: str, proficiency_level: int) -> bool:
        """Update proficiency level for a skill (0-100)"""
        if not 0 <= proficiency_level <= 100:
            return False

        if skill_name in self.__skills:
            self.__skills[skill_name] = proficiency_level
            self.__last_updated = datetime.now()
            return True
        return False

    def add_skill(self, skill_name: str, proficiency_level: int = 50) -> bool:
        """Add a new skill to the profile"""
        if skill_name not in self.__skills and 0 <= proficiency_level <= 100:
            self.__skills[skill_name] = proficiency_level
            self.__last_updated = datetime.now()
            return True
        return False

    def get_student_id(self) -> str:
        return self.__student_id

    def get_academic_level(self) -> str:
        return self.__academic_level

    def get_profile_data(self) -> Dict:
        """Get profile data for serialization"""
        return {
            'student_id': self.__student_id,
            'academic_level': self.__academic_level,
            'skills': self.__skills,
            'created_at': str(self.__created_at),
            'last_updated': str(self.__last_updated)
        }


class CareerSkillRequirement:
    """Defines skills required for a specific career path"""

    def __init__(self, career_name: str, field: str = None):
        self.__career_name = career_name
        self.__field = field
        self.__required_skills: Dict[str, Dict] = {}

    def add_skill_requirement(self, skill_name: str, min_proficiency: int,
                             importance: str = "Medium", learning_time_months: int = 6):
        """
        Add a skill requirement

        Args:
            skill_name: Name of the skill
            min_proficiency: Minimum proficiency required (0-100)
            importance: "High", "Medium", "Low"
            learning_time_months: Estimated months to learn if starting from scratch
        """
        self.__required_skills[skill_name] = {
            'min_proficiency': min_proficiency,
            'importance': importance,
            'learning_time_months': learning_time_months
        }

    def get_skills(self) -> Dict[str, Dict]:
        """Get all required skills"""
        return self.__required_skills.copy()

    def get_skill_requirement(self, skill_name: str) -> Optional[Dict]:
        """Get specific skill requirement"""
        return self.__required_skills.get(skill_name, {}).copy()

    def get_career_name(self) -> str:
        return self.__career_name

    def get_field(self) -> Optional[str]:
        return self.__field


class SkillGapAnalyzer:
    """Analyzes gaps between student skills and career requirements"""

    def __init__(self):
        self.__career_requirements: Dict[str, CareerSkillRequirement] = {}
        self._initialize_career_requirements()

    def _initialize_career_requirements(self):
        """Initialize predefined career skill requirements"""

        # Engineering Requirements
        engineering = CareerSkillRequirement("Software Engineer", "Engineering")
        engineering.add_skill_requirement("Advanced Mathematics", 80, "High", 8)
        engineering.add_skill_requirement("Problem Solving", 85, "High", 10)
        engineering.add_skill_requirement("Physics", 75, "High", 6)
        engineering.add_skill_requirement("Programming/Coding", 80, "High", 12)
        engineering.add_skill_requirement("Critical Thinking", 80, "High", 8)
        engineering.add_skill_requirement("Technical Aptitude", 75, "Medium", 6)
        self.__career_requirements["Software Engineer"] = engineering

        # Medical Requirements
        medical = CareerSkillRequirement("Physician/Doctor", "Medical")
        medical.add_skill_requirement("Biology", 85, "High", 6)
        medical.add_skill_requirement("Chemistry", 80, "High", 6)
        medical.add_skill_requirement("Problem Solving", 75, "High", 6)
        medical.add_skill_requirement("Research Skills", 70, "Medium", 8)
        medical.add_skill_requirement("Communication", 80, "High", 6)
        medical.add_skill_requirement("Empathy", 75, "High", 4)
        self.__career_requirements["Physician/Doctor"] = medical

        # Business Requirements
        business = CareerSkillRequirement("Business Manager", "Business")
        business.add_skill_requirement("Leadership", 80, "High", 8)
        business.add_skill_requirement("Communication", 85, "High", 6)
        business.add_skill_requirement("Analytical Thinking", 75, "High", 8)
        business.add_skill_requirement("Time Management", 80, "High", 4)
        business.add_skill_requirement("Teamwork", 80, "Medium", 4)
        business.add_skill_requirement("Financial Literacy", 70, "Medium", 10)
        self.__career_requirements["Business Manager"] = business

        # Law Requirements
        law = CareerSkillRequirement("Lawyer", "Law")
        law.add_skill_requirement("Critical Thinking", 85, "High", 8)
        law.add_skill_requirement("Communication", 90, "High", 6)
        law.add_skill_requirement("Research Skills", 85, "High", 8)
        law.add_skill_requirement("Writing Skills", 85, "High", 6)
        law.add_skill_requirement("Problem Solving", 80, "High", 6)
        law.add_skill_requirement("Argument Analysis", 80, "High", 8)
        self.__career_requirements["Lawyer"] = law

        # Design Requirements
        design = CareerSkillRequirement("UX/UI Designer", "Design")
        design.add_skill_requirement("Creativity", 85, "High", 6)
        design.add_skill_requirement("Visual Design", 80, "High", 8)
        design.add_skill_requirement("Problem Solving", 75, "High", 6)
        design.add_skill_requirement("Communication", 75, "Medium", 4)
        design.add_skill_requirement("Technical Aptitude", 70, "Medium", 8)
        design.add_skill_requirement("Attention to Detail", 80, "High", 2)
        self.__career_requirements["UX/UI Designer"] = design

    def analyze_gap(self, student_profile: SkillProfile,
                   career_name: str) -> Tuple[Dict, List[str], int]:
        """
        Analyze skill gap between student and career requirements

        Returns:
            Tuple of (gap_analysis_dict, missing_skills_list, total_learning_months)
        """
        if career_name not in self.__career_requirements:
            return {}, [], 0

        career_req = self.__career_requirements[career_name]
        student_skills = student_profile.get_skills()
        required_skills = career_req.get_skills()

        gap_analysis = {}
        missing_skills = []
        total_learning_time = 0

        for skill_name, requirement in required_skills.items():
            student_level = student_skills.get(skill_name, 0)
            min_required = requirement['min_proficiency']
            gap = max(0, min_required - student_level)

            gap_analysis[skill_name] = {
                'current_level': student_level,
                'required_level': min_required,
                'gap': gap,
                'importance': requirement['importance'],
                'learning_time_months': requirement['learning_time_months'],
                'mastered': gap == 0
            }

            if gap > 0:
                missing_skills.append(skill_name)
                # Add learning time for this skill
                if requirement['importance'] == "High":
                    total_learning_time += int(requirement['learning_time_months'] * 0.8)
                else:
                    total_learning_time += int(requirement['learning_time_months'] * 0.4)

        return gap_analysis, missing_skills, total_learning_time

    def get_missing_skills(self, student_profile: SkillProfile,
                          career_name: str) -> List[Tuple[str, Dict]]:
        """Get list of missing skills with details, prioritized by importance"""
        gap_analysis, missing_skills, _ = self.analyze_gap(student_profile, career_name)

        # Prioritize by importance (High > Medium > Low)
        importance_order = {"High": 0, "Medium": 1, "Low": 2}

        missing_with_details = [
            (skill, gap_analysis[skill])
            for skill in missing_skills
        ]

        missing_with_details.sort(
            key=lambda x: (importance_order.get(x[1]['importance'], 3), x[1]['gap']),
            reverse=True
        )

        return missing_with_details

    def get_learning_priority(self, student_profile: SkillProfile,
                             career_name: str) -> List[Dict]:
        """Get prioritized learning roadmap"""
        missing_skills = self.get_missing_skills(student_profile, career_name)

        learning_plan = []
        for skill_name, skill_data in missing_skills:
            learning_plan.append({
                'skill': skill_name,
                'current_level': skill_data['current_level'],
                'target_level': skill_data['required_level'],
                'gap_to_close': skill_data['gap'],
                'importance': skill_data['importance'],
                'estimated_months': skill_data['learning_time_months'],
                'action_items': self._get_action_items(skill_name, skill_data['importance'])
            })

        return learning_plan

    def _get_action_items(self, skill_name: str, importance: str) -> List[str]:
        """Generate action items for learning a skill"""
        action_map = {
            'Mathematics': ['Take advanced math courses', 'Solve practice problems daily', 'Join math clubs/competitions'],
            'Advanced Mathematics': ['Study calculus and algebra', 'Solve JEE/NEET level problems', 'Take online courses (Khan Academy, Coursera)'],
            'Physics': ['Attend physics labs', 'Watch educational videos', 'Solve numerical problems'],
            'Chemistry': ['Perform chemistry experiments', 'Study reaction mechanisms', 'Practice balancing equations'],
            'Biology': ['Do lab work', 'Read scientific journals', 'Understand biological processes'],
            'Problem Solving': ['Solve kata problems', 'Practice algorithmic challenges', 'Participate in hackathons'],
            'Programming/Coding': ['Learn Python or Java', 'Build 3-5 personal projects', 'Contribute to open source on GitHub'],
            'Communication': ['Join speaking clubs (Toastmasters)', 'Present in public', 'Take communication courses'],
            'Leadership': ['Lead team projects', 'Take leadership workshops', 'Mentor younger students'],
            'Critical Thinking': ['Study philosophy/logic', 'Analyze case studies', 'Debate complex topics'],
            'Research Skills': ['Conduct experiments', 'Write research papers', 'Read academic journals'],
            'Writing Skills': ['Write essays/blogs daily', 'Join writing groups', 'Practice technical writing'],
            'Creativity': ['Work on creative projects', 'Take design courses', 'Brainstorm regularly'],
            'Financial Literacy': ['Take finance courses (Udemy, Coursera)', 'Study investment basics', 'Track personal finances'],
            'Empathy': ['Volunteer work', 'Practice active listening', 'Study psychology basics'],
            'Time Management': ['Use productivity tools (Notion, Trello)', 'Plan weekly schedules', 'Set SMART goals'],
            'Teamwork': ['Join group projects', 'Participate in team sports', 'Attend team workshops'],
            'Analytical Thinking': ['Solve analytical problems', 'Learn data analysis (Excel, Python)', 'Study statistics'],
            'Attention to Detail': ['Do proofreading work', 'Practice QA testing', 'Review detailed documents'],
            'Visual Design': ['Take design courses (Figma, Adobe XD)', 'Practice UI/UX design', 'Study design principles'],
            'Technical Aptitude': ['Learn tools & software', 'Debug code', 'Troubleshoot systems'],
            'Argument Analysis': ['Study logical reasoning', 'Practice CLAT/LSAT questions', 'Debate and discuss topics'],
            'English': ['Read books daily', 'Practice grammar', 'Write essays'],
            'Digital Literacy': ['Learn MS Office/Google Suite', 'Practice typing', 'Learn basic computer skills'],
        }

        return action_map.get(skill_name, [
            'Take dedicated courses or workshops',
            'Practice consistently',
            'Seek mentorship in this area'
        ])

    def estimate_learning_path(self, student_profile: SkillProfile,
                              career_name: str) -> Dict:
        """Get comprehensive learning path with timeline"""
        gap_analysis, missing_skills, total_months = self.analyze_gap(student_profile, career_name)
        learning_priority = self.get_learning_priority(student_profile, career_name)

        return {
            'career': career_name,
            'missing_skills_count': len(missing_skills),
            'estimated_total_months': total_months,
            'estimated_completion_date': (
                datetime.now() + timedelta(days=total_months * 30)
            ).strftime('%B %Y'),
            'skills_to_learn': learning_priority,
            'gap_analysis': gap_analysis
        }

    def get_career_requirements(self, career_name: str) -> Optional[CareerSkillRequirement]:
        """Get career requirement object"""
        return self.__career_requirements.get(career_name)

    def get_all_careers(self) -> List[str]:
        """Get list of all available career requirements"""
        return list(self.__career_requirements.keys())
