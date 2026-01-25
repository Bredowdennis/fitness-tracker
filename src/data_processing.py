def merge_fitness_and_music(fitness_data, music_data):
    weekly_report = []

    # if there are no workouts for the week
    if not fitness_data:
        return [{"message": "No workouts this week"}]
    
    for workout in fitness_data:
        workout_type = workout["type"]

        if workout_type in ["Run", "Ride"]:
            playlist = music_data
        else:
            playlist = []

        weekly_report.append({
            "date": workout["date"],
            "activity": workout_type,
            "distance_miles": workout["distance_miles"],
            "avg_pace": workout["avg_pace_min_per_mile"],
            "playlist": playlist if playlist else ["No playlist available"]
        })

    return weekly_report
