# Fitness Tracker

A Python application that tracks fitness workouts and generates personalized music playlists to enhance training performance.

## Features (Planned)

- Pull workout data from Strava
- Analyze workout performance
- Generate HTML fitness reports
- Create workout-specific music playlists

## Tech Stack

- Python
- Strava API
- Spotify API
  - Spotify integration is modular and will be completed once API access becomes available. Mock data is currently used to support development and testing.

## Current Features

- Parses distance, pace, and activity type
- Mock Spotify integration (API temporarily unavailable)
- Pulls activity data from Strava API (fallback to mock data if API unavailable)
- Generates weekly workout reports with playlist suggestions (mock Spotify data)

## Planned Features

- Spotify API integration
- Playlist generation logic
- HTML/PDF report output
