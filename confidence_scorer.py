"""
Confidence Scoring System for Career Guidance
Implements Strategy Pattern with multiple scoring strategies
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Tuple
from datetime import datetime


class ConfidenceScorer(ABC):
    """Abstract base class for confidence scoring strategies"""

    @abstractmethod
    def calculate_score(self, scores: Dict, recommendation_data: Dict = None) -> int:
        """
        Calculate confidence score (0-100)

        Args:
            scores: Assessment scores from questionnaire
            recommendation_data: Additional data for scoring

        Returns:
            Confidence score as percentage (0-100)
        """
        pass

    @abstractmethod
    def get_factor_explanation(self) -> str:
        """Get explanation of what this scorer measures"""
        pass


class InterestBasedScorer(ConfidenceScorer):
    """Scores based on alignment of interests with recommendation"""

    def calculate_score(self, scores: Dict, recommendation_data: Dict = None) -> int:
        """
        Calculate interest-based confidence

        For 10th grade: Compare top scores
        For 12th grade: Compare interest scores with selected field
        """
        if not scores:
            return 50

        # Get the top score value
        max_score = max(scores.values()) if scores else 0
        total_score = sum(scores.values())

        if total_score == 0:
            return 50

        # Higher concentration in one area = higher confidence
        # If top score is 80% of total, confidence is high
        interest_concentration = (max_score / total_score) * 100

        # Map concentration to confidence (need 40%+ concentration for decent confidence)
        if interest_concentration >= 60:
            return 90  # Strong single interest
        elif interest_concentration >= 45:
            return 75  # Clear preference
        elif interest_concentration >= 35:
            return 60  # Moderate preference
        else:
            return 45  # Divided interests

    def get_factor_explanation(self) -> str:
        return "Interest Alignment - How strongly your interests match this career field"


class AptitudeBasedScorer(ConfidenceScorer):
    """Scores based on academic aptitude and subject performance"""

    def calculate_score(self, scores: Dict, recommendation_data: Dict = None) -> int:
        """
        Calculate aptitude-based confidence

        For 10th grade: Assume baseline aptitude
        For 12th grade: Higher scores indicate better subject performance
        """
        if not scores:
            return 55

        avg_score = sum(scores.values()) / len(scores) if scores else 0

        # Normalize to 0-100 scale
        normalized_avg = (avg_score / max(scores.values())) * 100 if max(scores.values()) > 0 else 50

        # Map average performance to confidence
        if normalized_avg >= 80:
            return 85  # Excellent aptitude
        elif normalized_avg >= 65:
            return 70  # Good aptitude
        elif normalized_avg >= 50:
            return 60  # Average aptitude
        else:
            return 45  # Below average - needs improvement

    def get_factor_explanation(self) -> str:
        return "Academic Aptitude - Your capability to excel in subjects required for this field"


class MarketDemandScorer(ConfidenceScorer):
    """Scores based on job market demand and career growth"""

    # Job market demand data (1-100 scale, updated periodically)
    CAREER_DEMAND_INDEX = {
        # 10th Grade - Stream Demand (2024-2030)
        'Science': 95,        # High demand: Engineering, Medical, Research
        'Commerce': 85,       # Good demand: Finance, Business, Startups
        'Arts': 70,           # Moderate demand: Civil Services, Law, Media

        # 12th Grade - Field Demand
        'Engineering & Technology': 98,  # AI, ML, Software in high demand
        'Medical & Healthcare': 96,       # Healthcare professionals in demand
        'Business & Management': 88,      # Startups, digital business growing
        'Law & Legal Studies': 80,        # Legal professionals in demand
        'Design & Creative Arts': 82,     # Digital design, UX/UI in demand
        'Social Sciences & Humanities': 65,  # Moderate, policy and research roles
    }

    def calculate_score(self, scores: Dict, recommendation_data: Dict = None) -> int:
        """
        Calculate market demand based confidence

        High market demand increases confidence
        """
        if not recommendation_data or 'field_name' not in recommendation_data:
            # Default reasonable demand score
            return 75

        field_name = recommendation_data.get('field_name', '')

        # Get demand index for this career/field
        demand_index = self.CAREER_DEMAND_INDEX.get(field_name, 70)

        # Map demand to confidence (high demand = higher confidence it's a good choice)
        if demand_index >= 95:
            return 85  # Exceptional demand
        elif demand_index >= 85:
            return 80  # High demand
        elif demand_index >= 75:
            return 70  # Good demand
        elif demand_index >= 65:
            return 60  # Moderate demand
        else:
            return 50  # Lower demand (but still viable)

    def get_factor_explanation(self) -> str:
        return "Market Demand - Job market prospects and industry growth for this career"


class CombinedScorer(ConfidenceScorer):
    """Combines multiple scoring strategies for comprehensive confidence"""

    def __init__(self):
        self.interest_scorer = InterestBasedScorer()
        self.aptitude_scorer = AptitudeBasedScorer()
        self.demand_scorer = MarketDemandScorer()

    def calculate_score(self, scores: Dict, recommendation_data: Dict = None) -> int:
        """
        Calculate combined confidence from multiple factors

        Weighting:
        - Interest alignment: 40% (most important)
        - Academic aptitude: 35%
        - Market demand: 25%
        """
        interest_score = self.interest_scorer.calculate_score(scores, recommendation_data)
        aptitude_score = self.aptitude_scorer.calculate_score(scores, recommendation_data)
        demand_score = self.demand_scorer.calculate_score(scores, recommendation_data)

        # Apply weights
        weighted_score = (
            (interest_score * 0.40) +
            (aptitude_score * 0.35) +
            (demand_score * 0.25)
        )

        return int(round(weighted_score))

    def get_factor_explanation(self) -> str:
        return "Combined Score - Weighted analysis of interest, aptitude, and market factors"

    def get_detailed_factors(self, scores: Dict, recommendation_data: Dict = None) -> Dict:
        """Get individual factor scores"""
        return {
            'interest_score': self.interest_scorer.calculate_score(scores, recommendation_data),
            'aptitude_score': self.aptitude_scorer.calculate_score(scores, recommendation_data),
            'demand_score': self.demand_scorer.calculate_score(scores, recommendation_data),
            'combined_score': self.calculate_score(scores, recommendation_data)
        }


class ConfidenceExplainer:
    """Generates human-readable explanations for confidence scores"""

    def __init__(self):
        self.scorer = CombinedScorer()

    def generate_explanation(self, confidence_score: int,
                           scores: Dict,
                           recommendation_data: Dict,
                           factors: Dict) -> str:
        """
        Generate detailed explanation for a confidence score

        Args:
            confidence_score: Overall confidence percentage
            scores: Assessment scores
            recommendation_data: Additional recommendation context
            factors: Individual factor scores from CombinedScorer

        Returns:
            Human-readable explanation text
        """
        explanation_parts = []

        # Determine confidence level
        if confidence_score >= 80:
            confidence_level = "Very High"
            confidence_emoji = "🟢"
        elif confidence_score >= 65:
            confidence_level = "High"
            confidence_emoji = "🟢"
        elif confidence_score >= 50:
            confidence_level = "Moderate"
            confidence_emoji = "🟡"
        else:
            confidence_level = "Low"
            confidence_emoji = "🔴"

        # Start explanation
        explanation_parts.append(f"{confidence_emoji} **Confidence Level: {confidence_level} ({confidence_score}%)**")
        explanation_parts.append("")

        # Interest analysis
        interest_score = factors.get('interest_score', 0)
        interest_analysis = self._explain_interest(interest_score, scores)
        explanation_parts.append(f"**📊 Interest Alignment ({interest_score}%)**")
        explanation_parts.append(interest_analysis)
        explanation_parts.append("")

        # Aptitude analysis
        aptitude_score = factors.get('aptitude_score', 0)
        aptitude_analysis = self._explain_aptitude(aptitude_score, scores)
        explanation_parts.append(f"**🎓 Academic Aptitude ({aptitude_score}%)**")
        explanation_parts.append(aptitude_analysis)
        explanation_parts.append("")

        # Market demand analysis
        demand_score = factors.get('demand_score', 0)
        demand_analysis = self._explain_demand(demand_score, recommendation_data)
        explanation_parts.append(f"**💼 Market Demand ({demand_score}%)**")
        explanation_parts.append(demand_analysis)
        explanation_parts.append("")

        # Overall recommendation
        overall = self._generate_overall_recommendation(confidence_score)
        explanation_parts.append("**Overall Assessment**")
        explanation_parts.append(overall)

        return "\n".join(explanation_parts)

    def _explain_interest(self, score: int, scores: Dict) -> str:
        """Explain interest alignment"""
        if not scores:
            return "Your interest profile could not be fully assessed."

        # Find the top interests
        sorted_interests = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        top_interest = sorted_interests[0][0] if sorted_interests else "Unknown"

        if score >= 80:
            return f"You have a strong, clear interest in {top_interest}. This is an excellent predictor of career satisfaction."
        elif score >= 65:
            return f"You show good alignment with {top_interest}. Your interests match well with this career path."
        elif score >= 50:
            return f"You have moderate interest in {top_interest}, but also show interest in other areas. You might want to explore more."
        else:
            return "Your interests are fairly diverse. Consider exploring more to find your primary passion."

    def _explain_aptitude(self, score: int, scores: Dict) -> str:
        """Explain academic aptitude"""
        if score >= 80:
            return "You demonstrate excellent academic aptitude for the required subjects. You have the capability to excel."
        elif score >= 65:
            return "You show good academic aptitude. With focused effort, you can succeed in this field."
        elif score >= 50:
            return "You have average academic readiness. Additional preparation and dedication will be needed."
        else:
            return "You may need to strengthen your foundational skills in key subjects before pursuing this path."

    def _explain_demand(self, score: int, recommendation_data: Dict) -> str:
        """Explain market demand"""
        if score >= 85:
            return "This career field has exceptional job market prospects and is experiencing strong growth. High employment potential."
        elif score >= 70:
            return "This career field has good market demand with healthy job opportunities and competitive salaries."
        elif score >= 55:
            return "This career field has moderate market demand. Opportunities exist but competition may be stronger."
        else:
            return "Market demand is lower, but specialized roles and niches still offer viable opportunities."

    def _generate_overall_recommendation(self, confidence_score: int) -> str:
        """Generate overall recommendation based on confidence"""
        if confidence_score >= 80:
            return "**This is an excellent match for you!** You have the right combination of interests, aptitude, and market opportunity. Pursue this path with confidence and focus on skill development."
        elif confidence_score >= 65:
            return "**This is a good match.** You have solid foundations in interest and aptitude. Continue exploring and prepare thoroughly for entrance exams and career requirements."
        elif confidence_score >= 50:
            return "**This is a reasonable option.** While not a perfect match, this path could work well for you. Spend time exploring alternatives and strengthening skills in required areas."
        else:
            return "**Consider exploring alternatives.** While possible, this path may require significant additional preparation. Look at complementary options that better align with your interests."

    def get_confidence_interpretation(self, score: int) -> Dict:
        """Get interpretation of confidence score"""
        if score >= 85:
            return {'level': 'Excellent', 'emoji': '🟢', 'recommendation': 'Highly recommended path'}
        elif score >= 70:
            return {'level': 'Good', 'emoji': '🟢', 'recommendation': 'Solid career choice'}
        elif score >= 55:
            return {'level': 'Moderate', 'emoji': '🟡', 'recommendation': 'Viable option, explore further'}
        elif score >= 40:
            return {'level': 'Low', 'emoji': '🔴', 'recommendation': 'Consider alternatives'}
        else:
            return {'level': 'Very Low', 'emoji': '🔴', 'recommendation': 'Look for different paths'}
