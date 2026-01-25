import os
import requests
from dotenv import load_dotenv

load_dotenv()

STRAVA_ACCESS_TOKEN = os.getenv("STRAVA_ACCESS_TOKEN")

BASE_URL = "https://www.strava.com/api/v3"

# Mock sample data
MOCK_ACTIVITIES = [
    {"name": "Morning Run", "type": "Run", "distance": 5000, "moving_time": 1500, "start_date": "2026-01-01T07:00:00Z"},
    {"name": "Evening Ride", "type": "Ride", "distance": 20000, "moving_time": 3600, "start_date": "2026-01-02T18:00:00Z"},
    {"name": "Lunchtime Walk", "type": "Walk", "distance": 2000, "moving_time": 1800, "start_date": "2026-01-03T12:00:00Z"}
]



def get_activities(per_page=10,use_mock=False):
    """
    Pull activities from Strava. Falls back to mock data if API fails or use_mock=True.
    """
    if use_mock or not STRAVA_ACCESS_TOKEN:
        print("Using mock Strava data")
        return MOCK_ACTIVITIES

    headers = {"Authorization": f"Bearer {STRAVA_ACCESS_TOKEN}"}

    try:
        response = requests.get(
            f"{BASE_URL}/athlete/activities",
            headers=headers,
            params={"per_page": per_page}
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching Strava data: {e}")
        print("Falling back to mock data")
        return MOCK_ACTIVITIES

# Parse activity data
def parse_activities(activities):
    parsed = []

    for activity in activities:
        parsed.append({
            "date": activity.get("start_date"),
            "type": activity.get("type"),
            "distance_miles": round(activity.get("distance", 0) / 1609.34, 2),
            "avg_pace_min_per_mile": (
                round((activity.get("moving_time", 0) / 60) /
                      (activity.get("distance", 1) / 1609.34), 2)
                if activity.get("distance", 0) > 0 else None
            )
        })

    return parsed