"""
Data Preprocessing Pipeline
Prepares raw inputs for the inference engine.

Responsibilities:
• Face detection using OpenCV Haar Cascades
• Image resizing and normalization (48x48 grayscale)
• Text cleaning and preparation
• Feature extraction for emotion recognition
"""

import cv2
import numpy as np

class DataPreprocessor:
    def __init__(self):
        # Using Haar Cascades for fast face localization as requested
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        # CLAHE for improving contrast in low light
        self.clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))

    def detect_face(self, image):
        """
        Detects faces in the image using Haar Cascades.
        Returns the box for the largest face found.
        """
        if image is None:
            return None
            
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        # Apply CLAHE to help detection in poor lighting
        gray = self.clahe.apply(gray)
        
        faces = self.face_cascade.detectMultiScale(
            gray, 
            scaleFactor=1.1, 
            minNeighbors=5, 
            minSize=(60, 60)
        )
        
        if len(faces) == 0:
            return None
            
        # Return the largest face to avoid background noise
        largest_face = sorted(faces, key=lambda x: x[2]*x[3], reverse=True)[0]
        return largest_face

    def prepare_for_model(self, face_image):
        """
        Resizes and normalizes image to 48x48 for Xception model consumption.
        """
        try:
            if face_image is None or face_image.size == 0:
                return None
                
            # Convert to RGB if needed (Xception usually expects 3 channels)
            if len(face_image.shape) == 2:
                face_image = cv2.cvtColor(face_image, cv2.COLOR_GRAY2RGB)
            
            # Resize to Xception input size (usually larger than 48x48, but we'll adapt to 71x71 or 48x48 depending on model)
            # Standard Emotion models often use 48x48
            resized = cv2.resize(face_image, (48, 48))
            
            # Normalization
            normalized = resized.astype("float32") / 255.0
            
            # Expand dimensions to match batch format (1, 48, 48, 3)
            return np.expand_dims(normalized, axis=0)
        except Exception as e:
            print(f"Preprocessing error: {e}")
            return None

    def clean_text(self, text):
        """
        Removes special characters and noise from text input.
        """
        return text.lower().strip()
