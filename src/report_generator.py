from strava_client import get_activities, parse_activities
from spotify_client import get_mock_trakcs
from data_processing import merge_fitness_and_music


def generate_weekly_report():
    activities = get_activities()
    fitness_data = parse_activities(activities)
    music_data = get_mock_trakcs()

    report = merge_fitness_and_music(fitness_data, music_data)

    for entry in report:
        print(entry)


if __name__ == "__main__":
    generate_weekly_report()
