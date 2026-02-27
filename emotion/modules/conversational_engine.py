import google.generativeai as genai
import os
import json

class ConversationalEngine:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        self.history = [] # Keep last 5 messages for context
        if self.api_key:
            genai.configure(api_key=self.api_key)
            # User requested 2.5 flash - providing it here, with auto-fallback to 1.5 if not found
            try:
                self.model = genai.GenerativeModel('gemini-2.5-flash')
            except:
                self.model = genai.GenerativeModel('gemini-1.5-flash')
        else:
            self.model = None

    def get_response(self, user_text, current_emotion, context=None):
        """Processes user text and emotion to return a tailored response."""
        # Update History
        self.history.append(f"User: {user_text}")
        if len(self.history) > 10: self.history.pop(0)
        
        history_context = "\n".join(self.history[-4:]) # Last 2 rounds
        
        prompt = f"""
        Role: You are a deeply personal AI Mentor. Your goal is to understand the user's mood and life context FIRST.
        
        Instruction: 
        1. Context of recent chat:
        {history_context}
        
        2. DO NOT force coding topics. If the user talks about their life, work, or general feelings, stay in that domain.
        3. Only bridge to coding analogies if it helps explain a life situation or if the user explicitly mentions coding.
        4. Be deeply conversational, warm, and responsive—like a supportive human mentor.
        5. Work exactly like ChatGPT: read the user's last message and respond directly to it.
        
        6. Set "analysis_complete": true as soon as the user shares a specific life situation, problem, or a clear emotional state. Do not wait for a fixed number of turns. If they are talking about something real, the analysis is complete.
        
        Return JSON ONLY:
        {{
            "response": "Your natural, direct response here",
            "detected_emotion": "Mood (e.g., Overwhelmed, Chill, Energetic, Sad)",
            "analysis_complete": true/false,
            "intent": "Intent",
            "strategy": "STANDARD"
        }}
        """
        
        if self.model:
            try:
                response = self.model.generate_content(prompt)
                text = response.text
                if '```json' in text: text = text.split('```json')[1].split('```')[0].strip()
                elif '```' in text: text = text.split('```')[1].split('```')[0].strip()
                result = json.loads(text)
                self.history.append(f"AI: {result.get('response')}")
                return result
            except Exception as e:
                print(f"LLM Error: {e}")
        
        return self._simulate_response(user_text, current_emotion)

    def _simulate_response(self, text, emotion):
        """Dynamic simulation that mimics ChatGPT responses if the model is down"""
        low_text = text.lower()
        
        if "hello" in low_text or "hii" in low_text or "hi" in low_text:
            return {
                "response": "Hello! I'm here for you. How has your day been so far?",
                "detected_emotion": "Neutral",
                "analysis_complete": False,
                "analysis_progress": 20
            }
        
        if "nothing" in low_text or "not much" in low_text:
            return {
                "response": "I see. Sometimes a quiet moment is exactly what we need. Are you taking things easy today?",
                "detected_emotion": "Chill",
                "analysis_complete": False,
                "analysis_progress": 40
            }
            
        if any(word in low_text for word in ["work", "project", "works", "complete"]):
            return {
                "response": "I hear that. Managing a workload can feel like a lot. What's the one thing making you feel most unsure right now?",
                "detected_emotion": "Overwhelmed",
                "analysis_complete": True,
                "analysis_progress": 100
            }

        return {
            "response": "Thanks for sharing that. what's been the most interesting part of your day?",
            "detected_emotion": "Neutral",
            "analysis_complete": False,
            "analysis_progress": 30
        }

    def get_content_recommendations(self, topic, emotion, category):
        """Generates content recommendations based on topic and emotion."""
        prompt = f"""
        Role: You are a sophisticated content curator for a learning & entertainment platform.
        User Context:
        - Emotion: {emotion} (Adjust recommendations to suit this mood)
        - Category: {category} (Movies, Arts, Motivation)
        - Search Query: "{topic}"

        Task: Recommend 5 specific pieces of content (Movies, Documentaries, Videos, or Artworks) that match the User's query and mood.
        
        For each item, provide:
        1. Title
        2. Platform (Netflix, Amazon Prime, YouTube, Disney+, or General Web)
        3. A direct search URL for that platform (e.g., https://www.netflix.com/search?q=Title)
        4. A short 1-sentence reason why it fits the mood.

        Return JSON ONLY:
        {{
            "recommendations": [
                {{
                    "title": "Example Title",
                    "platform": "Netflix",
                    "link": "https://www.netflix.com/search?q=Example+Title",
                    "reason": "Uplifting story to match your happy mood."
                }}
            ]
        }}
        """
        
        if self.model:
            try:
                response = self.model.generate_content(prompt)
                text = response.text
                if '```json' in text: text = text.split('```json')[1].split('```')[0].strip()
                elif '```' in text: text = text.split('```')[1].split('```')[0].strip()
                return json.loads(text)
            except Exception as e:
                print(f"LLM Recs Error: {e}")
        
        # Fallback
        return {
            "recommendations": [
                {
                    "title": f"Explore {topic} on YouTube",
                    "platform": "YouTube",
                    "link": f"https://www.youtube.com/results?search_query={topic}",
                    "reason": "General search result."
                }
            ]
        }

    def generate_mood_based_lesson(self, emotion, category, language="english"):
        """Generates personalized lesson content based on user's mood, category, and language."""
        
        # Define category-specific topics
        category_topics = {
            "tech": ["Python Programming", "Data Structures", "Web Development", "Machine Learning", "Algorithms"],
            "arts": ["Creative Coding", "Design Patterns", "Digital Art", "Animation Principles", "Color Theory"],
            "movies": ["Storytelling Techniques", "Narrative Structure", "Character Development", "Cinematography", "Script Writing"],
            "motivation": ["Goal Setting", "Productivity Hacks", "Time Management", "Growth Mindset", "Habit Formation"]
        }
        
        # Emotion-based tone adjustments
        emotion_tones = {
            "happy": "energetic, challenging, and engaging",
            "energetic": "fast-paced, exciting, and dynamic",
            "sad": "supportive, gentle, and encouraging",
            "stressed": "calming, simple, and reassuring",
            "overwhelmed": "clear, structured, and step-by-step",
            "neutral": "balanced, informative, and practical",
            "surprised": "intriguing, thought-provoking, and exploratory",
            "angry": "focused, direct, and empowering",
            "fearful": "safe, gradual, and confidence-building"
        }
        
        tone = emotion_tones.get(emotion.lower(), "balanced and informative")
        topics = category_topics.get(category.lower(), ["General Learning"])
        
        prompt = f"""
        Role: You are an expert educator creating personalized learning content.
        
        User Context:
        - Current Emotion: {emotion} (Adjust the lesson to be {tone})
        - Category: {category}
        - Language: {language}
        
        Task: Create a complete, engaging lesson on a topic from this category: {category}.
        
        Requirements:
        1. Choose ONE relevant topic from these suggestions: {', '.join(topics)}
        2. Adapt the complexity and tone to match the user's {emotion} mood
        3. Provide content in {language} language
        4. Include a practical example (code snippet for tech, creative exercise for arts, etc.)
        
        Return JSON ONLY with this exact structure:
        {{
            "title": "Lesson Title (concise, engaging)",
            "description": "2-3 paragraph explanation of the concept. Make it {tone}.",
            "example_type": "Type of example (e.g., 'Python Code', 'Exercise', 'Example')",
            "example_content": "Actual code snippet or practical example (formatted, ready to display)",
            "learning_objectives": [
                "Objective 1",
                "Objective 2",
                "Objective 3"
            ],
            "mood_note": "Brief note on how this lesson is adapted for {emotion} mood"
        }}
        
        IMPORTANT: 
        - For tech category, include actual working code examples
        - Keep examples concise but complete
        - Make the tone genuinely {tone}
        - Write in {language} language
        """
        
        if self.model:
            try:
                response = self.model.generate_content(prompt)
                text = response.text
                
                # Extract JSON from response
                if '```json' in text:
                    text = text.split('```json')[1].split('```')[0].strip()
                elif '```' in text:
                    text = text.split('```')[1].split('```')[0].strip()
                
                lesson_data = json.loads(text)
                return lesson_data
                
            except Exception as e:
                print(f"Lesson Generation Error: {e}")
                return self._get_fallback_lesson(emotion, category, language)
        
        return self._get_fallback_lesson(emotion, category, language)
    
    def _get_fallback_lesson(self, emotion, category, language):
        """Provides a fallback lesson when API fails."""
        fallback_lessons = {
            "tech": {
                "title": "Introduction to Variables",
                "description": "Variables are containers for storing data values. In programming, we use variables to hold information that can change during program execution. Think of them as labeled boxes where you can store different types of data.",
                "example_type": "Python Code",
                "example_content": "# Variable examples\nname = 'Alice'\nage = 25\nis_student = True\n\nprint(f'{name} is {age} years old')",
                "learning_objectives": [
                    "Understand what variables are",
                    "Learn how to declare variables",
                    "Practice using different data types"
                ],
                "mood_note": f"This lesson is adapted for your {emotion} mood with clear, simple examples."
            },
            "arts": {
                "title": "Color Theory Basics",
                "description": "Colors have the power to evoke emotions and create visual harmony. Understanding the color wheel and how colors interact helps you create more impactful designs. Primary colors (red, blue, yellow) combine to create all other colors.",
                "example_type": "Exercise",
                "example_content": "Try this: Pick 3 colors that represent your current mood. Notice how they make you feel when placed together.",
                "learning_objectives": [
                    "Understand primary and secondary colors",
                    "Learn about color harmony",
                    "Apply color psychology"
                ],
                "mood_note": f"This creative exploration matches your {emotion} energy."
            },
            "movies": {
                "title": "The Three-Act Structure",
                "description": "Most compelling stories follow a three-act structure: Setup, Confrontation, and Resolution. This framework helps create engaging narratives with clear beginnings, middles, and ends. Understanding this structure improves both watching and creating stories.",
                "example_type": "Example",
                "example_content": "Act 1: Hero's ordinary world\nAct 2: Hero faces challenges\nAct 3: Hero overcomes and transforms",
                "learning_objectives": [
                    "Identify the three-act structure",
                    "Understand story pacing",
                    "Apply structure to your own stories"
                ],
                "mood_note": f"This storytelling lesson resonates with your {emotion} state."
            },
            "motivation": {
                "title": "The Power of Small Wins",
                "description": "Big goals can feel overwhelming, but breaking them into small, achievable steps creates momentum. Each small win releases dopamine, motivating you to continue. This approach makes progress feel natural and sustainable.",
                "example_type": "Exercise",
                "example_content": "Today's Challenge:\n1. Pick ONE small task\n2. Complete it fully\n3. Celebrate your win\n4. Build on tomorrow",
                "learning_objectives": [
                    "Break down large goals",
                    "Build positive momentum",
                    "Develop consistent habits"
                ],
                "mood_note": f"This motivational approach supports your {emotion} journey."
            }
        }
        
        return fallback_lessons.get(category.lower(), fallback_lessons["tech"])
