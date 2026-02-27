import requests
import sys

BASE_URL = "http://localhost:5000"

def test_auth():
    print("--- Testing Nexa Learn API ---")
    
    # 1. Test Signup
    signup_data = {"username": "testuser_unique", "password": "password123"}
    try:
        r = requests.post(f"{BASE_URL}/api/signup", json=signup_data)
        print(f"Signup: {r.status_code} - {r.json()}")
    except Exception as e:
        print(f"Signup Failed: {e}")

    # 2. Test Login
    login_data = {"username": "testuser_unique", "password": "password123"}
    try:
        r = requests.post(f"{BASE_URL}/api/login", json=login_data)
        print(f"Login: {r.status_code} - {r.json()}")
    except Exception as e:
        print(f"Login Failed: {e}")

    # 3. Test Save Progress
    progress_data = {
        "username": "testuser_unique",
        "features_used": "AI Chat,Camera Mode",
        "current_plan": "Intro to Nexa APIs"
    }
    try:
        r = requests.post(f"{BASE_URL}/api/save-progress", json=progress_data)
        print(f"Save Progress: {r.status_code} - {r.json()}")
    except Exception as e:
        print(f"Save Progress Failed: {e}")

if __name__ == "__main__":
    test_auth()
