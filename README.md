# FitPulse

A Django web app for personalised fitness and nutrition planning. Users set a goal (bulk or cut), get a
matching meal plan and workout plan, log what they eat, and track their weight over time.

## Features

- **Accounts:** register, log in and out; new users are sent to a profile setup step.
- **Profile:** age, gender, height, weight, goal and preferred foods, with BMI and BMI category calculated from the profile.
- **Dashboard:** shows the active meal plan and workout plan that match the user's goal.
- **Food log:** search the local food database, log servings, and see daily calorie, protein, carb, fat and fibre totals.
- **USDA integration:** search the [USDA FoodData Central](https://fdc.nal.usda.gov/) API and log foods from the results.
  The endpoint requires login, and upstream failures return a 503 and are logged.
- **Analytics:** charts (Chart.js) for today's nutrition and weight history; logging a weight also updates the profile.
- **Management commands** to seed foods, exercises, workout plans and meal plans, and to import foods from USDA.

## Tech stack

Python, Django 6, SQLite, Bootstrap 5, Chart.js, `requests`, `python-dotenv`.

## Getting started

```bash
git clone <your-repo-url> && cd FitPulse
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env        # add your USDA_API_KEY (free: https://fdc.nal.usda.gov/api-key-signup)

python manage.py migrate

# Load the starter data (run in this order)
python manage.py seed_foods
python manage.py seed_workouts
python manage.py seed_workout_plans
python manage.py seed_plans

python manage.py createsuperuser      # optional, for /admin/
python manage.py runserver
```

Then open <http://127.0.0.1:8000/> and register an account.
`python manage.py import_usda_foods` additionally imports a few foods from the USDA API (needs `USDA_API_KEY`).

## Configuration

| Variable | Purpose | Default |
|---|---|---|
| `USDA_API_KEY` | USDA FoodData Central key | none (USDA features are disabled without it) |
| `DJANGO_SECRET_KEY` | Django secret key | insecure development key |
| `DJANGO_DEBUG` | Debug mode | `True` |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated hostnames | empty |

## Tests

```bash
python manage.py test
```

Covers registration, login protection, BMI calculation, weight logging and the USDA search endpoint.

## Project layout

| App | Responsibility |
|---|---|
| `accounts` | registration and login |
| `profiles` | user profile, BMI, weight log |
| `nutrition` | foods, food log, USDA search and import |
| `planner` | meal plans, meals and meal items |
| `workouts` | exercises and workout plans |
| `dashboard` | goal-based dashboard and analytics |

## Status

Built as a semester project. It uses SQLite and development defaults; before deploying, set `DJANGO_DEBUG=False`,
a real `DJANGO_SECRET_KEY` and `DJANGO_ALLOWED_HOSTS`.
