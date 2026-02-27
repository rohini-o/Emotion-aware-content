"""
User Input Module
Handles user data collection and validation.

Responsibilities:
• Receives base64 encoded webcam images
• Processes text input from learner responses
• Validates and structures input data
"""

import base64
import re

class UserInputHandler:
    def __init__(self):
        pass

    def receive_image(self, base64_string):
        """
        Decodes base64 string to raw image data.
        """
        try:
            if "," in base64_string:
                base64_string = base64_string.split(",")[1]
            return base64.b64decode(base64_string)
        except Exception as e:
            print(f"Error decoding image: {e}")
            return None

    def process_text(self, text):
        """
        Sanitizes and prepares learner response text.
        """
        return text.strip()

    def validate_input(self, data):
        """
        Validates structure of incoming data packet.
        """
        if not data:
            return False
        return True
