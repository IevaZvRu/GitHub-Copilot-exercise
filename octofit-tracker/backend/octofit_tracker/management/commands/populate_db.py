from django.core.management.base import BaseCommand
from django.conf import settings

from pymongo import MongoClient

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        client = MongoClient('localhost', 27017)
        db = client['octofit_db']

        # Drop collections if they exist
        for col in ['users', 'teams', 'activities', 'leaderboard', 'workouts']:
            db[col].drop()

        # Users (superheroes)
        users = [
            {"name": "Superman", "email": "superman@dc.com", "team": "dc"},
            {"name": "Batman", "email": "batman@dc.com", "team": "dc"},
            {"name": "Wonder Woman", "email": "wonderwoman@dc.com", "team": "dc"},
            {"name": "Iron Man", "email": "ironman@marvel.com", "team": "marvel"},
            {"name": "Captain America", "email": "cap@marvel.com", "team": "marvel"},
            {"name": "Black Widow", "email": "widow@marvel.com", "team": "marvel"},
        ]
        db['users'].insert_many(users)
        db['users'].create_index([('email', 1)], unique=True)

        # Teams
        teams = [
            {"name": "marvel", "members": ["ironman@marvel.com", "cap@marvel.com", "widow@marvel.com"]},
            {"name": "dc", "members": ["superman@dc.com", "batman@dc.com", "wonderwoman@dc.com"]},
        ]
        db['teams'].insert_many(teams)

        # Activities
        activities = [
            {"user_email": "superman@dc.com", "activity": "flying", "duration": 60},
            {"user_email": "ironman@marvel.com", "activity": "flying", "duration": 45},
            {"user_email": "batman@dc.com", "activity": "training", "duration": 90},
            {"user_email": "cap@marvel.com", "activity": "running", "duration": 30},
        ]
        db['activities'].insert_many(activities)

        # Leaderboard
        leaderboard = [
            {"team": "marvel", "points": 200},
            {"team": "dc", "points": 180},
        ]
        db['leaderboard'].insert_many(leaderboard)

        # Workouts
        workouts = [
            {"user_email": "superman@dc.com", "workout": "strength", "reps": 100},
            {"user_email": "ironman@marvel.com", "workout": "cardio", "reps": 80},
        ]
        db['workouts'].insert_many(workouts)

        self.stdout.write(self.style.SUCCESS('octofit_db populated with test data.'))
