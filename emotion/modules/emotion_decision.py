"""
Decision Logic Module
Routes the learning path based on emotion analysis.

Responsibilities:
• Validates emotion confidence threshold
• Determines if content adaptation is needed
• Routes to appropriate content generation strategy
"""

class EmotionDecisionEngine:
    def __init__(self, confidence_threshold=0.6):
        self.threshold = confidence_threshold

    def should_adapt(self, confidence):
        """
        Determines if the emotion signal is strong enough to trigger adaptation.
        """
        return confidence >= self.threshold

    def determine_strategy(self, emotion):
        """
        Maps emotion to high-level pedagogical strategy.
        """
        if emotion in ['Confused', 'Frustrated']:
            return "SUPPORT_MODE"
        elif emotion in ['Bored']:
            return "ENGAGEMENT_MODE"
        elif emotion in ['Happy', 'Engaged']:
            return "CHALLENGE_MODE"
        else:
            return "STANDARD_FLOW"
