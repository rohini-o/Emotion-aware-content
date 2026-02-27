"""
Adaptive Content Generator
Rule-based generation of educational material actions.

Responsibilities:
• Confused/Frustrated: Simplified explanations, examples, hints
• Bored: Interactive content, questions, challenges
• Engaged/Happy: Advanced material, increased difficulty
• Neutral: Standard learning flow
"""

class AdaptiveContentGenerator:
    def __init__(self):
        pass

    def generate_content(self, emotion, topic):
        """
        Returns a content dictionary based on the emotion and topic.
        """
        strategy = self._get_strategy(emotion)
        
        if strategy == "SIMPLIFY":
            return self._generate_simplified(topic)
        elif strategy == "INTERACTIVE":
            return self._generate_interactive(topic)
        elif strategy == "ADVANCED":
            return self._generate_advanced(topic)
        else:
            return self._generate_standard(topic)

    def _get_strategy(self, emotion):
        if emotion in ['Confused', 'Frustrated']:
            return "SIMPLIFY"
        elif emotion == 'Bored':
            return "INTERACTIVE"
        elif emotion in ['Happy', 'Engaged']:
            return "ADVANCED"
        return "STANDARD"

    def _generate_simplified(self, topic):
        return {
            "type": "explanation",
            "content": f"Let's break down {topic} into smaller pieces...",
            "hint": "Think of it like a recipe..."
        }

    def _generate_interactive(self, topic):
        return {
            "type": "quiz",
            "content": f"Quick challenge on {topic}!",
            "action": "Trigger gamified quiz"
        }

    def _generate_advanced(self, topic):
        return {
            "type": "deep_dive",
            "content": f"Advanced concepts in {topic}...",
            "challenge": "Optimize this code..."
        }

    def _generate_standard(self, topic):
        return {
            "type": "lecture",
            "content": f"Standard lesson on {topic}."
        }
