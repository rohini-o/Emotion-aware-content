"""
Simplified Emotion-Aware E-Learning System
Main Flask Application
"""

from flask import Flask, render_template, request, jsonify
from simple_emotion_detector import SimpleEmotionDetector
from content_manager import ContentManager
from modules.conversational_engine import ConversationalEngine
from modules.db_manager import DatabaseManager
import base64
import numpy as np
from PIL import Image
import io
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__, static_folder='static', template_folder='static')

# Initialize modules
emotion_detector = SimpleEmotionDetector()
content_manager = ContentManager()
conversational_engine = ConversationalEngine()
db_manager = DatabaseManager()


@app.route('/api/recommend-content', methods=['POST'])
def recommend_content():
    """
    Get AI-generated content recommendations
    """
    try:
        data = request.get_json()
        topic = data.get('topic', '')
        emotion = data.get('emotion', 'Neutral')
        category = data.get('category', 'Movies')
        
        if not topic:
            return jsonify({'success': False, 'error': 'No topic provided'}), 400
            
        recommendations = conversational_engine.get_content_recommendations(topic, emotion, category)
        
        return jsonify({
            'success': True,
            'recommendations': recommendations.get('recommendations', [])
        })
    except Exception as e:
        print(f"Error in recommend_content: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/generate-lesson', methods=['POST'])
def generate_lesson():
    """
    Generate personalized lesson content based on user's mood, category, and language
    """
    try:
        data = request.get_json()
        emotion = data.get('emotion', 'Neutral')
        category = data.get('category', 'tech')
        language = data.get('language', 'english')
        
        # Generate lesson using conversational engine
        lesson_data = conversational_engine.generate_mood_based_lesson(emotion, category, language)
        
        return jsonify({
            'success': True,
            'lesson': lesson_data
        })
    except Exception as e:
        print(f"Error in generate_lesson: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/chat', methods=['POST'])
def chat():
    """
    Intelligent chat endpoint using LLM and Emotion
    """
    try:
        data = request.get_json()
        user_text = data.get('text', '')
        emotion = data.get('emotion', 'Neutral')
        
        if not user_text:
            return jsonify({'success': False, 'error': 'No text provided'}), 400
            
        # Get AI response tailored to intent and emotion
        response_data = conversational_engine.get_response(user_text, emotion)
        
        # Optionally generate new content based on strategy
        new_content = None
        if response_data.get('intent') in ['NEED_HELP', 'PRACTICE']:
            strategy = response_data.get('strategy', 'STANDARD')
            # Map strategy to content generation
            # Pass any relevant context if available
            new_content = content_manager.generate_content(emotion, category='tech')
            
        return jsonify({
            'success': True,
            'message': response_data.get('response'),
            'detected_emotion': response_data.get('detected_emotion'),
            'intent': response_data.get('intent'),
            'content': new_content
        })
        
    except Exception as e:
        print(f"Error in chat: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/')
def index():
    """Serve the main interface"""
    return render_template('index.html')


@app.route('/api/detect-emotion', methods=['POST'])
def detect_emotion():
    """
    Detect emotion from webcam image
    
    Expected JSON:
    {
        "image": "base64_encoded_image"
    }
    
    Returns:
    {
        "emotion": "Happy/Neutral/Confused/Frustrated/Sad",
        "confidence": 0.75,
        "face_detected": true
    }
    """
    try:
        data = request.get_json()
        image_data = data.get('image')
        
        if not image_data:
            return jsonify({
                'success': False,
                'error': 'No image provided'
            }), 400
        
        # Decode base64 image
        if ',' in image_data:
            image_data = image_data.split(',')[1]
        
        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))
        image_array = np.array(image)
        
        # Detect emotion
        result = emotion_detector.detect_emotion(image_array)
        
        return jsonify({
            'success': True,
            **result
        })
        
    except Exception as e:
        print(f"Error in detect_emotion: {e}")
        return jsonify({
            'success': False,
            'error': str(e),
            'emotion': 'Neutral',
            'confidence': 0.0,
            'face_detected': False
        }), 500


@app.route('/api/get-content', methods=['POST'])
def get_content():
    """
    Get adaptive content based on emotion
    
    Expected JSON:
    {
        "emotion": "Happy/Neutral/etc",
        "type": "quiz" or "video" or "all"
    }
    
    Returns:
    {
        "quiz": {...},
        "video": {...},
        "message": "...",
        "emoji": "😊"
    }
    """
    try:
        data = request.get_json()
        
        emotion = data.get('emotion', 'Neutral')
        content_type = data.get('type', 'all')
        category = data.get('category', 'all')
        language = data.get('language', 'english') # Default to english
        
        # Generate content
        content = content_manager.generate_content(emotion, content_type, category=category, language=language)
        
        return jsonify({
            'success': True,
            'content': content
        })
        
    except Exception as e:
        print(f"Error in get_content: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/check-answer', methods=['POST'])
def check_answer():
    """
    Check quiz answer
    
    Expected JSON:
    {
        "selected": 0,
        "correct": 0
    }
    
    Returns:
    {
        "correct": true/false,
        "message": "..."
    }
    """
    try:
        data = request.get_json()
        
        selected = data.get('selected')
        correct = data.get('correct')
        
        is_correct = selected == correct
        
        if is_correct:
            messages = [
                "🎉 Correct! You're amazing!",
                "⭐ Perfect! You got it!",
                "🌟 Excellent work!",
                "💯 That's right! Well done!",
                "🎯 Bullseye! Great job!"
            ]
        else:
            messages = [
                "💪 Not quite, but keep trying!",
                "🌈 Good effort! Try again!",
                "📚 Almost there! Give it another shot!",
                "🎓 Learning from mistakes is great!",
                "✨ Don't worry, you'll get the next one!"
            ]
        
        import random
        message = random.choice(messages)
        
        return jsonify({
            'success': True,
            'correct': is_correct,
            'message': message
        })
        
    except Exception as e:
        print(f"Error in check_answer: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/save-progress', methods=['POST'])
def save_progress():
    """
    Save user progress and feature usage to SQLite
    """
    try:
        data = request.get_json()
        username = data.get('username', 'Guest')
        features_used = data.get('features_used', '')
        current_plan = data.get('current_plan', 'None')
        
        db_manager.save_or_update_progress(username, features_used, current_plan)
        
        # Log to console for verification
        print(f"✅ Progress Saved: {username} | Features: {features_used} | Plan: {current_plan}")
        
        return jsonify({'success': True})
    except Exception as e:
        print(f"Error in save_progress: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/signup', methods=['POST'])
def signup():
    """Register a new user"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        email = data.get('email')
        
        if not username or not password:
            return jsonify({'success': False, 'error': 'Username and password required'}), 400
            
        success = db_manager.create_user(username, password, email)
        if success:
            return jsonify({'success': True, 'message': 'User created successfully'})
        else:
            return jsonify({'success': False, 'error': 'Username already exists'}), 409
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/login', methods=['POST'])
def login():
    """Authenticate user"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if db_manager.validate_login(username, password):
            return jsonify({'success': True, 'username': username})
        else:
            return jsonify({'success': False, 'error': 'Invalid username or password'}), 401
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/history', methods=['GET'])
def get_history():
    """Fetch all users and progress for the portal"""
    try:
        users = db_manager.get_all_users()
        progress = db_manager.get_all_progress()
        
        # Format for JSON
        user_list = [
            {'id': u[0], 'username': u[1], 'email': u[2], 'created_at': u[3], 'last_login': u[4]} 
            for u in users
        ]
        progress_list = [
            {'id': p[0], 'username': p[1], 'features': p[2], 'plan': p[3], 'updated': p[4]} 
            for p in progress
        ]
        
        return jsonify({
            'success': True, 
            'users': user_list,
            'progress': progress_list
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


if __name__ == '__main__':
    print("=" * 70)
    print("🎓 Simplified Emotion-Aware E-Learning System")
    print("=" * 70)
    print("📍 Access: http://localhost:5000")
    print("🎥 Camera: Will request webcam access")
    print("🎯 Features: Emotion Detection → Adaptive Quizzes & Videos")
    print("=" * 70)
    # Enable reloader so Python changes take effect without manual restart
    app.run(debug=True, use_reloader=True, host='0.0.0.0', port=5000)
