import requests

API_KEY = "108e1a01edmsh3ff911d353c8307p112513jsn9cfa443880ef"
BASE_URL = "https://cricbuzz-cricket.p.rapidapi.com"

HEADERS = {
    "x-rapidapi-key": API_KEY,
    "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
}

def get_live_matches():
    try:
        url = f"{BASE_URL}/matches/v1/live"
        response = requests.get(url, headers=HEADERS)
        return response.json()
    except Exception as e:
        print(f"Error fetching live matches: {e}")
        return None

def get_recent_matches():
    try:
        url = f"{BASE_URL}/matches/v1/recent"
        response = requests.get(url, headers=HEADERS)
        return response.json()
    except Exception as e:
        print(f"Error fetching recent matches: {e}")
        return None

def get_upcoming_matches():
    try:
        url = f"{BASE_URL}/matches/v1/upcoming"
        response = requests.get(url, headers=HEADERS)
        return response.json()
    except Exception as e:
        print(f"Error fetching upcoming matches: {e}")
        return None

# Test API
if __name__ == "__main__":
    print("Testing API connection...")
    data = get_live_matches()
    if data:
        print("✅ API working!")
        print(data)
    else:
        print("❌ API failed!")