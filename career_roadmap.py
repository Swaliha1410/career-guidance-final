"""
Career Roadmap System for Career Guidance
Provides step-by-step guidance with milestones and timelines
"""

from abc import ABC, abstractmethod
from typing import Dict, List
from datetime import datetime, timedelta
from dataclasses import dataclass, field


@dataclass
class Milestone:
    """Represents a milestone in the career roadmap"""
    id: str
    stage: str
    title: str
    description: str
    duration_months: int
    start_month: int  # 1-12, months from now
    key_activities: List[str]
    success_criteria: List[str]
    skills_to_develop: List[str] = field(default_factory=list)
    completed: bool = False
    completion_date: str = None
    notes: str = ""

    def get_timeline_text(self) -> str:
        """Get human-readable timeline"""
        start_date = datetime.now() + timedelta(days=self.start_month * 30)
        end_date = start_date + timedelta(days=self.duration_months * 30)
        return f"{start_date.strftime('%B %Y')} - {end_date.strftime('%B %Y')}"

    def get_progress_percentage(self) -> int:
        """Get progress percentage (0-100)"""
        if self.completed:
            return 100
        return 0

    def to_dict(self) -> Dict:
        """Serialize to dictionary"""
        return {
            'id': self.id,
            'stage': self.stage,
            'title': self.title,
            'description': self.description,
            'duration_months': self.duration_months,
            'start_month': self.start_month,
            'key_activities': self.key_activities,
            'success_criteria': self.success_criteria,
            'skills_to_develop': self.skills_to_develop,
            'completed': self.completed,
            'completion_date': self.completion_date,
            'notes': self.notes
        }


class CareerRoadmap(ABC):
    """Abstract base class for career roadmaps"""

    def __init__(self, student_name: str, academic_level: str, recommended_field: str):
        self.student_name = student_name
        self.academic_level = academic_level
        self.recommended_field = recommended_field
        self.milestones: List[Milestone] = []
        self.created_at = datetime.now()
        self._generate_milestones()

    @abstractmethod
    def _generate_milestones(self):
        """Generate milestones for this roadmap"""
        pass

    def get_milestones(self) -> List[Milestone]:
        """Get all milestones"""
        return self.milestones.copy()

    def get_milestone(self, milestone_id: str) -> Milestone:
        """Get specific milestone by ID"""
        for milestone in self.milestones:
            if milestone.id == milestone_id:
                return milestone
        return None

    def mark_milestone_complete(self, milestone_id: str, notes: str = "") -> bool:
        """Mark a milestone as completed"""
        milestone = self.get_milestone(milestone_id)
        if milestone:
            milestone.completed = True
            milestone.completion_date = datetime.now().strftime('%Y-%m-%d')
            milestone.notes = notes
            return True
        return False

    def get_current_stage(self) -> str:
        """Get current stage in roadmap"""
        for milestone in self.milestones:
            if not milestone.completed:
                return milestone.stage
        return "Completed"

    def get_overall_progress(self) -> float:
        """Get overall progress percentage"""
        if not self.milestones:
            return 0
        completed = sum(1 for m in self.milestones if m.completed)
        return (completed / len(self.milestones)) * 100

    def get_next_milestone(self) -> Milestone:
        """Get the next incomplete milestone"""
        for milestone in self.milestones:
            if not milestone.completed:
                return milestone
        return None

    def to_dict(self) -> Dict:
        """Serialize to dictionary"""
        return {
            'student_name': self.student_name,
            'academic_level': self.academic_level,
            'recommended_field': self.recommended_field,
            'created_at': str(self.created_at),
            'current_stage': self.get_current_stage(),
            'overall_progress': self.get_overall_progress(),
            'milestones': [m.to_dict() for m in self.milestones]
        }


class TenthGradeRoadmap(CareerRoadmap):
    """Roadmap for 10th grade students"""

    def _generate_milestones(self):
        """Generate milestones for 10th to 12th grade transition"""

        # Stage 1: Stream Selection & Preparation
        self.milestones.append(Milestone(
            id='m1_stream_selection',
            stage='Stage 1',
            title='Stream Selection & Decision',
            description='Make your final stream choice based on interests and strengths',
            duration_months=1,
            start_month=0,
            key_activities=[
                'Review assessment results thoroughly',
                'Consult with parents, teachers, and guidance counselors',
                'Research what each stream offers',
                'Make final stream decision'
            ],
            success_criteria=[
                'Clear stream choice confirmed',
                'Understand subject combinations',
                'Know college requirements for chosen stream'
            ],
            skills_to_develop=['Decision-making', 'Research skills', 'Communication']
        ))

        # Stage 2: 11th-12th Grade Preparation
        self.milestones.append(Milestone(
            id='m2_preparation',
            stage='Stage 2',
            title='Class 11-12 Academic Preparation',
            description='Build strong foundation in chosen stream subjects',
            duration_months=24,
            start_month=1,
            key_activities=[
                'Focus on core subjects for chosen stream',
                'Maintain consistent grades',
                'Develop problem-solving skills',
                'Participate in seminars and workshops'
            ],
            success_criteria=[
                'Score 70%+ in all subjects',
                'Understand concept fundamentals',
                'Develop subject-specific interests'
            ],
            skills_to_develop=['Problem Solving', 'Critical Thinking', 'Time Management', 'Research Skills']
        ))

        # Stage 3: Entrance Exam Preparation
        if 'Science' in self.recommended_field:
            exam_focus = 'JEE Main / NEET'
        elif 'Commerce' in self.recommended_field:
            exam_focus = 'CUET / BBA Entrance'
        else:
            exam_focus = 'CUET / CLAT'

        self.milestones.append(Milestone(
            id='m3_entrance_prep',
            stage='Stage 3',
            title=f'Entrance Exam Preparation ({exam_focus})',
            description=f'Intensive preparation for {exam_focus} exams',
            duration_months=12,
            start_month=18,
            key_activities=[
                f'Enroll in {exam_focus} coaching (if needed)',
                'Solve previous year papers',
                'Take mock tests weekly',
                'Identify weak areas and improve',
                'Study time management for exams'
            ],
            success_criteria=[
                f'Mock test score in top 10-20%',
                'Complete entire syllabus',
                'Solve past 5 years papers'
            ],
            skills_to_develop=['Exam strategy', 'Time management', 'Problem-solving', 'Stress management']
        ))

        # Stage 4: College Selection & Application
        self.milestones.append(Milestone(
            id='m4_college_selection',
            stage='Stage 4',
            title='College Selection & Admission',
            description='Research colleges and complete admission process',
            duration_months=6,
            start_month=24,
            key_activities=[
                'Research colleges in your stream',
                'Get exam results and cut-offs',
                'Complete college applications',
                'Attend counseling sessions',
                'Fill college preferences'
            ],
            success_criteria=[
                'Sorted colleges by preferences',
                'Completed all applications',
                'Got admission in preferred college'
            ],
            skills_to_develop=['Research skills', 'Decision-making', 'Organization']
        ))

        # Stage 5: Career Planning
        self.milestones.append(Milestone(
            id='m5_career_planning',
            stage='Stage 5',
            title='Initial Career Path Planning',
            description='Map out career options and specializations',
            duration_months=12,
            start_month=24,
            key_activities=[
                'Explore specialization options in chose stream',
                'Understand career paths available',
                'Connect with professionals in field',
                'Plan for internships and projects',
                'Research higher studies options'
            ],
            success_criteria=[
                'Know 3-4 career options',
                'Identified specialization interests',
                'Planned for skill development'
            ],
            skills_to_develop=['Planning', 'Networking', 'Skill assessment', 'Initiative']
        ))


class TwelfthGradeRoadmap(CareerRoadmap):
    """Roadmap for 12th grade students"""

    def _generate_milestones(self):
        """Generate milestones for 12th grade onwards"""

        # Stage 1: Entrance Exam Preparation
        if 'Engineering' in self.recommended_field:
            exams = 'JEE Main/Advanced, BITSAT'
            duration = 10
        elif 'Medical' in self.recommended_field:
            exams = 'NEET UG'
            duration = 12
        elif 'Law' in self.recommended_field:
            exams = 'CLAT, LSAT India, AILET'
            duration = 8
        elif 'Business' in self.recommended_field:
            exams = 'CUET, DU JAT, CAT'
            duration = 12
        else:
            exams = 'Subject-specific entrance exams'
            duration = 8

        self.milestones.append(Milestone(
            id='m1_entrance_prep',
            stage='Stage 1',
            title=f'Entrance Exam Preparation ({exams})',
            description=f'Intensive preparation for {exams} exams',
            duration_months=duration,
            start_month=0,
            key_activities=[
                f'Enroll in coaching for {exams}',
                'Study from standardized resources',
                'Solve previous year papers (5 years)',
                'Take 2 mock tests per week',
                'Maintain health and manage stress'
            ],
            success_criteria=[
                'Consistent mock test scores in 90+%ile',
                'Complete entire exam syllabus',
                'Achieve target score in practice'
            ],
            skills_to_develop=['Time management', 'Exam strategy', 'Problem-solving', 'Stress management']
        ))

        # Stage 2: Board Exam / Final Year Academics
        self.milestones.append(Milestone(
            id='m2_board_exams',
            stage='Stage 2',
            title='12th Board Exams Preparation',
            description='Score well in board exams for college eligibility',
            duration_months=6,
            start_month=3,
            key_activities=[
                'Revise entire syllabus',
                'Solve board exam papers',
                'Create study notes and summaries',
                'Take practice tests',
                'Maintain consistency in studies'
            ],
            success_criteria=[
                'Score 80%+ in board exams',
                'Complete entire curriculum',
                'Develop subject mastery'
            ],
            skills_to_develop=['Consistency', 'Subject mastery', 'Writing skills', 'Time management']
        ))

        # Stage 3: College/University Selection
        self.milestones.append(Milestone(
            id='m3_college_selection',
            stage='Stage 3',
            title='College/University Selection & Admission',
            description='Get admission to top colleges for your field',
            duration_months=6,
            start_month=8,
            key_activities=[
                'Get entrance exam results',
                'Research colleges based on cut-offs',
                'Shortlist 5-10 colleges',
                'Participate in counseling',
                'Fill college preferences',
                'Confirm admission with documentation'
            ],
            success_criteria=[
                'Admission confirmed in desired college',
                'Top-tier college in ranking',
                'Affordable options selected'
            ],
            skills_to_develop=['Decision-making', 'Research skills', 'Organization', 'Planning']
        ))

        # Stage 4: Specialization & Course Selection
        self.milestones.append(Milestone(
            id='m4_specialization',
            stage='Stage 4',
            title='Choose Specialization/Major',
            description='Select specialization aligned with career goals',
            duration_months=3,
            start_month=12,
            key_activities=[
                'Explore specialization options',
                'Meet course advisors',
                'Research career prospects of each',
                'Connect with seniors in field',
                'Finalize specialization choice'
            ],
            success_criteria=[
                'Clear specialization chosen',
                'Understand curriculum',
                'Aligned with long-term goals'
            ],
            skills_to_develop=['Planning', 'Career research', 'Goal setting', 'Networking']
        ))

        # Stage 5: Professional Development (Year 2-3)
        self.milestones.append(Milestone(
            id='m5_skill_building',
            stage='Stage 5',
            title='Skill Building & Minor Specializations',
            description='Develop practical skills beyond coursework',
            duration_months=24,
            start_month=12,
            key_activities=[
                'Take online courses in emerging skills',
                'Learn programming/software tools',
                'Participate in projects and competitions',
                'Gain certifications (if relevant)',
                'Build projects for portfolio'
            ],
            success_criteria=[
                'Earned 2-3 relevant certifications',
                'Built impressive project portfolio',
                'Proficient in 2-3 tech skills'
            ],
            skills_to_develop=['Technical skills', 'Project management', 'Learning agility', 'Innovation']
        ))

        # Stage 6: Internship & Work Experience
        self.milestones.append(Milestone(
            id='m6_internship',
            stage='Stage 6',
            title='Internship & Professional Experience',
            description='Gain real-world experience in your field',
            duration_months=6,
            start_month=24,
            key_activities=[
                'Apply to internships in field',
                'Prepare resume and portfolio',
                'Interview preparation',
                'Complete internship (3-6 months)',
                'Get strong recommendations'
            ],
            success_criteria=[
                'Completed 2+ meaningful internships',
                'Received strong letters of recommendation',
                'Gained practical industry experience'
            ],
            skills_to_develop=['Professional communication', 'Industry knowledge', 'Networking', 'Leadership']
        ))

        # Stage 7: Job/Higher Studies Options
        self.milestones.append(Milestone(
            id='m7_career_options',
            stage='Stage 7',
            title='Job Search / Higher Studies Application',
            description='Explore job opportunities or pursue higher education',
            duration_months=6,
            start_month=42,
            key_activities=[
                'Prepare resume and portfolio',
                'Apply to companies or grad programs',
                'Attend campus placements',
                'Interview with companies',
                'Research graduate programs if interested'
            ],
            success_criteria=[
                'Received job offers from top companies (or)',
                'Accepted to prestigious grad program',
                'Starting salary 8+ LPA (if job route)',
                'Target university confirmation (if studies)'
            ],
            skills_to_develop=['Resume writing', 'Interview skills', 'Negotiation', 'Professional branding']
        ))

        # Stage 8: Career Launch & Growth
        self.milestones.append(Milestone(
            id='m8_career_launch',
            stage='Stage 8',
            title='Career Launch & Initial Growth',
            description='Begin professional journey and develop expertise',
            duration_months=24,
            start_month=48,
            key_activities=[
                'Settle into first job/program',
                'Build professional network',
                'Develop domain expertise',
                'Take on challenging projects',
                'Plan for career advancement'
            ],
            success_criteria=[
                'Performing well in first role',
                'Building professional relationships',
                'On track for promotion',
                'Developing specialized skills'
            ],
            skills_to_develop=['Leadership', 'Technical depth', 'Mentoring', 'Strategic thinking']
        ))


class RoadmapBuilder:
    """Factory for creating appropriate roadmaps"""

    @staticmethod
    def create_roadmap(student_name: str, academic_level: str, recommended_field: str) -> CareerRoadmap:
        """Create appropriate roadmap based on academic level"""
        if academic_level == "10th":
            return TenthGradeRoadmap(student_name, academic_level, recommended_field)
        else:  # 12th
            return TwelfthGradeRoadmap(student_name, academic_level, recommended_field)
