from strava_client import get_activities, parse_activities
from spotify_client import get_mock_tracks
from data_processing import merge_fitness_and_music


def format_playlist(playlist):
    result = []
    for s in playlist:
        if isinstance(s, dict):
            result.append(s.get("song") or s.get("title", "Unknown Song"))
        elif isinstance(s, str):
            result.append(s)
        else:
            result.append("Unknown Song")
    return result

def generate_weekly_report():
     # Pull real data if available; fallback automatically
    activities = get_activities(per_page=10)
    fitness_data = parse_activities(activities)

    music_data = get_mock_tracks()

    report = merge_fitness_and_music(fitness_data, music_data)

    print("\n--- Weekly Workout Report ---\n")
    for entry in report:
        print(f"Date: {entry.get('date')}")
        print(f"Activity: {entry.get('activity')}")
        print(f"Distance (miles): {entry.get('distance_miles')}")
        print(f"Avg Pace (min/mile): {entry.get('avg_pace')}")
        playlist = entry.get('playlist', [])
        print(f"Playlist: {format_playlist(playlist) if playlist else 'No songs'}")
        print("-" * 30)


if __name__ == "__main__":
    generate_weekly_report()
