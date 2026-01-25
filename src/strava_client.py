import os
import requests
from dotenv import load_dotenv

load_dotenv()

STRAVA_ACCESS_TOKEN = os.getenv("STRAVA_ACCESS_TOKEN")

BASE_URL = "https://www.strava.com/api/v3"

def get_activities(per_page=10):
    headers = {
        "Authorization": f"Bearer {STRAVA_ACCESS_TOKEN}"
    }

    response = requests.get(
         f"{BASE_URL}/athlete?access_token={STRAVA_ACCESS_TOKEN}",
        headers=headers,
        params={"per_page": per_page}
    )

    response.raise_for_status()
    return response.json()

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