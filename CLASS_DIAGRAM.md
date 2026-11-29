# Class Diagram - Career Guidance System with Parent Mode

## 📐 Complete System Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         CAREER GUIDANCE SYSTEM                          │
│                    with Observer Pattern & Parent Mode                  │
└─────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│                          CORE USER HIERARCHY                             │
└──────────────────────────────────────────────────────────────────────────┘

                            ┌─────────────┐
                            │    User     │ (Base Class)
                            │  (models.py)│
                            ├─────────────┤
                            │ - username  │
                            │ - password  │
                            │ - email     │
                            │ - created_at│
                            ├─────────────┤
                            │ + verify_password()│
                            │ + get_username()   │
                            │ + get_email()      │
                            └──────┬──────┘
                                   │
                    ┌──────────────┴──────────────┐
                    │                             │
            ┌───────▼────────┐          ┌────────▼────────┐
            │    Student     │          │     Parent      │
            │  (models.py)   │          │(parent_models.py)│
            ├────────────────┤          ├─────────────────┤
            │ - full_name    │          │ - full_name     │
            │ - age          │          │ - phone         │
            │ - academic_level│         │ - linked_students│
            │ - assessment_results│     │ - notifications │
            │ - recommendations│        │ - max_budget    │
            │ - skill_profile│          │ - suggested_careers│
            ├────────────────┤          ├─────────────────┤
            │ + get_full_name()│        │ + link_student()│
            │ + get_age()    │          │ + get_notifications()│
            │ + get_recommendations()│  │ + set_education_budget()│
            │ + get_skill_profile()│    │ + filter_colleges_by_budget()│
            └────────────────┘          │ + set_suggested_career()│
                                        │ + update() [Observer]│
                                        └─────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│                         OBSERVER PATTERN                                 │
└──────────────────────────────────────────────────────────────────────────┘

        ┌─────────────────┐                    ┌──────────────────┐
        │    Observer     │◄───────────────────│     Subject      │
        │      (ABC)      │                    │                  │
        ├─────────────────┤                    ├──────────────────┤
        │                 │                    │ - observers[]    │
        ├─────────────────┤                    ├──────────────────┤
        │ + update()      │                    │ + attach(observer)│
        │   [abstract]    │                    │ + detach(observer)│
        └────────▲────────┘                    │ + notify(event)  │
                 │                             └────────▲─────────┘
                 │                                      │
                 │                                      │
        ┌────────┴────────┐              ┌─────────────┴──────────────┐
        │     Parent      │              │  StudentWithObserver       │
        │  (implements    │              │  (wraps Student)           │
        │   Observer)     │              ├────────────────────────────┤
        ├─────────────────┤              │ - _student: Student        │
        │ + update()      │              │ - __quiz_answers_private   │
        │   [implemented] │              ├────────────────────────────┤
        └─────────────────┘              │ + complete_assessment()    │
                                         │ + complete_milestone()     │
                                         │ + update_skill()           │
                                         │ + get_aptitude_summary()   │
                                         │   [public - for parents]   │
                                         │ + get_quiz_answers()       │
                                         │   [private - student only] │
                                         └────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│                      AUTHENTICATION MANAGERS                             │
└──────────────────────────────────────────────────────────────────────────┘

    ┌──────────────────────┐              ┌──────────────────────────┐
    │   AuthManager        │              │  ParentAuthManager       │
    │  (auth_manager.py)   │              │(parent_auth_manager.py)  │
    ├──────────────────────┤              ├──────────────────────────┤
    │ - data_file          │              │ - data_file              │
    │ - users: Dict        │              │ - parents: Dict          │
    ├──────────────────────┤              ├──────────────────────────┤
    │ + register_student() │              │ + register_parent()      │
    │ + login()            │              │ + login()                │
    │ + update_student_results()│         │ + link_student_to_parent()│
    │ + get_user_data()    │              │ + update_parent_budget() │
    └──────────────────────┘              │ + update_parent_suggestion()│
                                          └──────────────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│                         ASSESSMENT SYSTEM                                │
└──────────────────────────────────────────────────────────────────────────┘

                        ┌──────────────────┐
                        │   Assessment     │ (Abstract Base)
                        │      (ABC)       │
                        ├──────────────────┤
                        │ - student        │
                        │ - questions[]    │
                        │ - scores{}       │
                        ├──────────────────┤
                        │ + generate_questions() [abstract]│
                        │ + calculate_scores()   [abstract]│
                        │ + generate_recommendations() [abstract]│
                        └────────┬─────────┘
                                 │
                  ┌──────────────┴──────────────┐
                  │                             │
        ┌─────────▼──────────┐      ┌──────────▼─────────┐
        │TenthGradeAssessment│      │TwelfthGradeAssessment│
        ├────────────────────┤      ├────────────────────┤
        │ - stream_categories│      │ - field_categories │
        │ - college_manager  │      │ - college_manager  │
        │ - confidence_scorer│      │ - confidence_scorer│
        ├────────────────────┤      ├────────────────────┤
        │ + generate_questions()│   │ + generate_questions()│
        │ + calculate_scores()  │   │ + calculate_scores()  │
        │ + generate_recommendations()│ + generate_recommendations()│
        └────────────────────┘      └────────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│                      CONFIDENCE SCORING SYSTEM                           │
└──────────────────────────────────────────────────────────────────────────┘

                    ┌──────────────────────┐
                    │ ConfidenceScorer     │ (Abstract - Strategy Pattern)
                    │       (ABC)          │
                    ├──────────────────────┤
                    │ + calculate_score()  │ [abstract]
                    │ + get_factor_explanation() [abstract]│
                    └──────────┬───────────┘
                               │
        ┌──────────────────────┼──────────────────────┐
        │                      │                      │
┌───────▼────────┐  ┌─────────▼────────┐  ┌─────────▼────────┐
│InterestBased   │  │AptitudeBased     │  │MarketDemand      │
│Scorer          │  │Scorer            │  │Scorer            │
├────────────────┤  ├──────────────────┤  ├──────────────────┤
│+ calculate_score()│ + calculate_score()│ + calculate_score()│
└────────────────┘  └──────────────────┘  └──────────────────┘
                               │
                    ┌──────────▼───────────┐
                    │  CombinedScorer      │
                    ├──────────────────────┤
                    │ - interest_scorer    │
                    │ - aptitude_scorer    │
                    │ - demand_scorer      │
                    ├──────────────────────┤
                    │ + calculate_score()  │
                    │   (weighted average) │
                    │ + get_detailed_factors()│
                    └──────────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│                         SKILL ANALYSIS SYSTEM                            │
└──────────────────────────────────────────────────────────────────────────┘

    ┌──────────────────┐         ┌──────────────────────┐
    │  SkillProfile    │         │CareerSkillRequirement│
    ├──────────────────┤         ├──────────────────────┤
    │ - student_id     │         │ - career_name        │
    │ - academic_level │         │ - field              │
    │ - skills: Dict   │         │ - required_skills{}  │
    ├──────────────────┤         ├──────────────────────┤
    │ + get_skills()   │         │ + add_skill_requirement()│
    │ + update_skill() │         │ + get_skills()       │
    │ + add_skill()    │         └──────────────────────┘
    └──────────────────┘                    │
                                            │
                                ┌───────────▼──────────┐
                                │ SkillGapAnalyzer     │
                                ├──────────────────────┤
                                │ - career_requirements{}│
                                ├──────────────────────┤
                                │ + analyze_gap()      │
                                │ + get_missing_skills()│
                                │ + get_learning_priority()│
                                │ + estimate_learning_path()│
                                └──────────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│                         ROADMAP SYSTEM                                   │
└──────────────────────────────────────────────────────────────────────────┘

        ┌──────────────┐                ┌──────────────────┐
        │  Milestone   │◄───────────────│  CareerRoadmap   │ (Abstract)
        │  (dataclass) │                │      (ABC)       │
        ├──────────────┤                ├──────────────────┤
        │ - id         │                │ - student_name   │
        │ - title      │                │ - academic_level │
        │ - description│                │ - recommended_field│
        │ - duration   │                │ - milestones[]   │
        │ - activities[]│               ├──────────────────┤
        │ - completed  │                │ + _generate_milestones() [abstract]│
        ├──────────────┤                │ + get_milestones()│
        │ + to_dict()  │                │ + mark_milestone_complete()│
        └──────────────┘                │ + get_overall_progress()│
                                        └────────┬─────────┘
                                                 │
                                  ┌──────────────┴──────────────┐
                                  │                             │
                        ┌─────────▼────────┐        ┌──────────▼─────────┐
                        │TenthGradeRoadmap │        │TwelfthGradeRoadmap │
                        ├──────────────────┤        ├────────────────────┤
                        │ (5 milestones)   │        │ (8 milestones)     │
                        ├──────────────────┤        ├────────────────────┤
                        │ + _generate_milestones()│ │ + _generate_milestones()│
                        └──────────────────┘        └────────────────────┘
                                                 │
                                        ┌────────▼─────────┐
                                        │ RoadmapBuilder   │ (Factory)
                                        ├──────────────────┤
                                        │ + create_roadmap()│
                                        └──────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│                         PARENT-SPECIFIC CLASSES                          │
└──────────────────────────────────────────────────────────────────────────┘

    ┌──────────────────────┐              ┌──────────────────────┐
    │  ParentDashboard     │              │  CareerComparison    │
    │(parent_dashboard.py) │              │ (parent_models.py)   │
    ├──────────────────────┤              ├──────────────────────┤
    │ - parent: Parent     │              │ [Static Methods]     │
    │ - auth_manager       │              ├──────────────────────┤
    ├──────────────────────┤              │ + create_comparison()│
    │ + show_overview()    │              │ + _calculate_metrics()│
    │ + show_notifications()│             │ + _calculate_alignment()│
    │ + show_child_progress()│            │ + _generate_recommendation()│
    │ + show_financial_roi_dashboard()│   └──────────────────────┘
    │ + show_bridge_view() │
    │ + show_scholarship_tracker()│
    └──────────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│                         MAIN APPLICATION                                 │
└──────────────────────────────────────────────────────────────────────────┘

                ┌────────────────────────────────────┐
                │CareerGuidanceAppWithParentMode     │
                │  (app_with_parent_mode.py)         │
                ├────────────────────────────────────┤
                │ - auth_manager: AuthManager        │
                │ - parent_auth_manager: ParentAuthManager│
                ├────────────────────────────────────┤
                │ + run()                            │
                │ + _show_landing_page()             │
                │ + _show_student_dashboard()        │
                │ + _show_parent_dashboard()         │
                │ + _attach_parent_observers()       │
                └────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│                         SUPPORTING CLASSES                               │
└──────────────────────────────────────────────────────────────────────────┘

    ┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐
    │CollegeDataManager│    │ExamDeadlineManager│   │ConfidenceExplainer│
    ├──────────────────┤    ├──────────────────┤    ├──────────────────┤
    │ + get_colleges_by_stream()│ + get_relevant_exams()│ + generate_explanation()│
    │ + get_colleges_by_field()│  + get_urgent_deadlines()│ + get_confidence_interpretation()│
    └──────────────────┘    └──────────────────┘    └──────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│                         RELATIONSHIPS LEGEND                             │
└──────────────────────────────────────────────────────────────────────────┘

    ──────►   Inheritance (is-a)
    ◄─────►   Association (has-a)
    ◄─ ─ ─►   Dependency (uses)
    ◄═════►   Composition (owns)
    ◄─────┐   Implementation (implements)

┌──────────────────────────────────────────────────────────────────────────┐
│                         KEY DESIGN PATTERNS                              │
└──────────────────────────────────────────────────────────────────────────┘

1. OBSERVER PATTERN
   Subject: StudentWithObserver
   Observer: Parent
   Purpose: Real-time notifications

2. STRATEGY PATTERN
   Context: CombinedScorer
   Strategies: InterestBasedScorer, AptitudeBasedScorer, MarketDemandScorer
   Purpose: Flexible confidence calculation

3. FACTORY PATTERN
   Factory: RoadmapBuilder
   Products: TenthGradeRoadmap, TwelfthGradeRoadmap
   Purpose: Create appropriate roadmap type

4. TEMPLATE METHOD PATTERN
   Abstract: Assessment
   Concrete: TenthGradeAssessment, TwelfthGradeAssessment
   Purpose: Define assessment algorithm structure

┌──────────────────────────────────────────────────────────────────────────┐
│                         DATA FLOW                                        │
└──────────────────────────────────────────────────────────────────────────┘

STUDENT COMPLETES ASSESSMENT:
┌─────────┐     ┌──────────────────┐     ┌────────┐     ┌────────┐
│ Student │────►│StudentWithObserver│────►│Subject │────►│Parent  │
│ submits │     │.complete_assessment()│  │.notify()│    │.update()│
└─────────┘     └──────────────────┘     └────────┘     └────────┘
                                                              │
                                                              ▼
                                                    ┌──────────────────┐
                                                    │ Notification     │
                                                    │ Created          │
                                                    └──────────────────┘

PARENT VIEWS CHILD'S PROGRESS:
┌────────┐     ┌──────────────┐     ┌────────────┐     ┌──────────┐
│ Parent │────►│ParentDashboard│────►│AuthManager │────►│Student   │
│ clicks │     │.show_child_progress()│.get_user_data()│Data      │
└────────┘     └──────────────┘     └────────────┘     └──────────┘
                      │
                      ▼
            ┌──────────────────┐
            │ Aptitude Summary │
            │ (Public Data)    │
            └──────────────────┘

PARENT FILTERS COLLEGES BY BUDGET:
┌────────┐     ┌────────────────┐     ┌──────────────────┐
│ Parent │────►│Parent          │────►│Filtered Colleges │
│ sets   │     │.filter_colleges_by_budget()│ (Affordable)│
│ budget │     └────────────────┘     └──────────────────┘
└────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│                         ENCAPSULATION BOUNDARIES                         │
└──────────────────────────────────────────────────────────────────────────┘

STUDENT (Private):
├── __quiz_answers_private ❌ Not accessible to parents
├── __password ❌ Not accessible to anyone
└── Detailed question responses ❌ Private

STUDENT (Public - Accessible to Parents):
├── get_aptitude_summary() ✅
├── get_full_name() ✅
├── get_academic_level() ✅
├── get_recommendations() ✅
└── Skills summary ✅

PARENT (Private):
├── __password_hash ❌
├── __notifications ❌ (accessed via getters)
└── __parent_suggested_careers ❌ (accessed via getters)

PARENT (Public):
├── get_notifications() ✅
├── get_linked_students() ✅
├── get_education_budget() ✅
└── get_suggested_career() ✅
```

---

## 📊 Sequence Diagrams

### Sequence 1: Student Assessment Completion with Parent Notification

```
Student          StudentWithObserver    Subject         Parent          ParentDashboard
  │                      │                │               │                    │
  │ submit_assessment()  │                │               │                    │
  ├─────────────────────►│                │               │                    │
  │                      │                │               │                    │
  │                      │ complete_assessment()          │                    │
  │                      ├───────────────►│               │                    │
  │                      │                │               │                    │
  │                      │                │ notify()      │                    │
  │                      │                ├──────────────►│                    │
  │                      │                │               │                    │
  │                      │                │               │ update()           │
  │                      │                │               ├───────────────────►│
  │                      │                │               │                    │
  │                      │                │               │ create_notification│
  │                      │                │               │◄───────────────────┤
  │                      │                │               │                    │
  │◄─────────────────────┤                │               │                    │
  │ Success              │                │               │                    │
```

### Sequence 2: Parent Views Child's Progress

```
Parent          ParentDashboard    AuthManager      Student Data
  │                    │                │                 │
  │ click "Progress"   │                │                 │
  ├───────────────────►│                │                 │
  │                    │                │                 │
  │                    │ get_user_data()│                 │
  │                    ├───────────────►│                 │
  │                    │                │                 │
  │                    │                │ fetch_data()    │
  │                    │                ├────────────────►│
  │                    │                │                 │
  │                    │                │◄────────────────┤
  │                    │◄───────────────┤                 │
  │                    │                │                 │
  │                    │ get_aptitude_summary()           │
  │                    ├─────────────────────────────────►│
  │                    │                │                 │
  │                    │◄─────────────────────────────────┤
  │                    │                │                 │
  │◄───────────────────┤                │                 │
  │ Display Progress   │                │                 │
```

---

## 🎯 Summary

This class diagram demonstrates:

1. **Clean Inheritance Hierarchy** - User → Student/Parent
2. **Observer Pattern** - Real-time parent notifications
3. **Encapsulation** - Private quiz answers, public aptitude summary
4. **Strategy Pattern** - Flexible confidence scoring
5. **Factory Pattern** - Roadmap creation
6. **Separation of Concerns** - Each class has single responsibility
7. **Scalability** - Easy to add Admin/Counselor roles

**Total Classes:** 25+  
**Design Patterns:** 4  
**Lines of Code:** ~3000+  
**OOP Principles:** All demonstrated
