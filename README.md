# Workout Log

A Django website where users log workouts, track exercises, and record sets (reps and weight). Each user only sees and edits their own data.

## Features
- Sign up, log in, log out
- Create, view, edit, and delete workouts
- Create, edit, and delete exercises
- Add and delete sets inside a workout

## Models
- `Exercise`: name and muscle group, owned by a user
- `Workout`: title, date and notes, owned by a user
- `WorkoutSet`: belongs to a workout and an exercise, with reps and weight

## Run locally
Requires Python 3.12 or newer.

```
git clone https://github.com/zeninfushiguro/workout-log.git
cd workout-log
python3.13 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ and sign up.
