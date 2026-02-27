import requests
import sys

BASE_URL = "http://localhost:5000"

def test_auth_features():
    print("--- Testing Nexa Learn Advanced Auth ---")
    
    # 1. Test Signup with Email
    username = "testuser_email_check"
    signup_data = {
        "username": username,
        "password": "password123",
        "email": "test@nexalearn.com"
    }
    
    try:
        r = requests.post(f"{BASE_URL}/api/signup", json=signup_data)
        print(f"Signup (with Email): {r.status_code} - {r.json()}")
    except Exception as e:
        print(f"Signup Failed: {e}")

    # 2. Test Login (Should update last_login)
    login_data = {"username": username, "password": "password123"}
    try:
        r = requests.post(f"{BASE_URL}/api/login", json=login_data)
        print(f"Login: {r.status_code} - {r.json()}")
    except Exception as e:
        print(f"Login Failed: {e}")

    # 3. Test History Portal (Should return our user)
    try:
        r = requests.get(f"{BASE_URL}/api/history")
        data = r.json()
        print(f"History Portal: {r.status_code} - Success: {data.get('success')}")
        
        users = data.get('users', [])
        found = any(u['username'] == username and u['email'] == "test@nexalearn.com" for u in users)
        print(f"User '{username}' found in history with email? {found}")
        
        # Check if last_login is set
        user_record = next((u for u in users if u['username'] == username), {})
        print(f"Last Login Timestamp: {user_record.get('last_login')}")
        
    except Exception as e:
        print(f"History Portal Failed: {e}")

if __name__ == "__main__":
    test_auth_features()
