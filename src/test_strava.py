from strava_client import get_activities, parse_activities

activities = get_activities()
parsed = parse_activities(activities)




for a in parsed:
    print(a)