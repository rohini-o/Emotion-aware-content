import requests
import json

BASE_URL = "http://localhost:5000"

def test_recommendations():
    print("--- Testing Content Recommendation API ---")
    
    # Test Case 1: Happy Movies
    payload = {
        "topic": "Inspiring Space Movies",
        "emotion": "Happy",
        "category": "Movies"
    }
    
    try:
        print(f"Requesting: {payload['topic']} ({payload['emotion']})...")
        r = requests.post(f"{BASE_URL}/api/recommend-content", json=payload)
        data = r.json()
        
        if data.get('success'):
            print("✅ Success! Recommendations received:")
            recs = data.get('recommendations', [])
            for i, item in enumerate(recs):
                print(f"  {i+1}. {item.get('title')} [{item.get('platform')}]")
                print(f"     Link: {item.get('link')}")
        else:
            print(f"❌ Failed: {data.get('error')}")
            
    except Exception as e:
        print(f"Error: {e}")

    print("\n")

    # Test Case 2: Sad Art
    payload2 = {
        "topic": "Calming Blue Paintings",
        "emotion": "Sad",
        "category": "Arts"
    }
    
    try:
        print(f"Requesting: {payload2['topic']} ({payload2['emotion']})...")
        r = requests.post(f"{BASE_URL}/api/recommend-content", json=payload2)
        data = r.json()
        
        if data.get('success'):
            print("✅ Success! Recommendations received:")
            recs = data.get('recommendations', [])
            for i, item in enumerate(recs):
                print(f"  {i+1}. {item.get('title')} [{item.get('platform')}]")
        else:
            print(f"❌ Failed: {data.get('error')}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_recommendations()
