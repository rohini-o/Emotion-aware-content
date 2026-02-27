from modules.preprocessing import DataPreprocessor
from modules.emotion_recognition import EmotionRecognizer
import cv2
import numpy as np

class SimpleEmotionDetector:
    def __init__(self):
        print("🚀 Initializing Advanced Emotion Detection System...")
        self.preprocessor = DataPreprocessor()
        self.recognizer = EmotionRecognizer()
        print("✅ Advanced Detector Ready!")

    def detect_emotion(self, image):
        """
        Detect emotion using Advanced Preprocessing and Xception CNN (with fallback)
        """
        try:
            # 1. Detect Face
            face_box = self.preprocessor.detect_face(image)
            
            if face_box is None:
                return {
                    'emotion': 'Neutral',
                    'confidence': 0.0,
                    'face_detected': False
                }
            
            x, y, w, h = face_box
            face_roi = image[y:y+h, x:x+w]
            
            # 2. Prepare for Model
            processed_face = self.preprocessor.prepare_for_model(face_roi)
            
            if processed_face is None:
                 return {
                    'emotion': 'Neutral',
                    'confidence': 0.0,
                    'face_detected': True
                }
            
            # 3. Predict Emotion
            result = self.recognizer.predict_emotion(processed_face)
            
            return {
                'emotion': result['emotion'],
                'confidence': result['confidence'],
                'face_detected': True
            }
            
        except Exception as e:
            print(f"❌ Critical Detection Error: {e}")
            return {
                'emotion': 'Neutral',
                'confidence': 0.0,
                'face_detected': False
            }
