
# Workout Backend API

A RESTful backend API built with Flask and SQLAlchemy for managing workouts, exercises, and workout routines.

The API allows users to create workouts, manage exercises, and assign exercises to workouts with specific training details such as sets, repetitions, or duration.

## Features

- Create, retrieve, and delete workouts.
- Create, retrieve, and delete exercises.
- Add exercises to existing workouts.
- Support multiple exercises in one workout.
- Reuse exercises across different workouts.
- Support strength exercises using sets and repetitions.
- Support timed exercises using duration.
- Validate incoming data using Marshmallow.
- Enforce model-level and database-level constraints.
- Database migrations using Flask-Migrate.
- Sample database records using a seed script.
- Automated API tests using Pytest.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLAlchemy
- Marshmallow
- Flask-Migrate
- SQLite
- Pytest

## Project Structure

```text
Workout_Backend_API/
│
├── server/
│   ├── models/
│   │   ├── workout.py
│   │   ├── exercise.py
│   │   └── workout_exercise.py
│   │
│   ├── schemas/
│   │   ├── workout_schema.py
│   │   ├── exercise_schema.py
│   │   └── workout_exercise_schema.py
│   │
│   ├── routes/
│   │   ├── workouts.py
│   │   ├── exercises.py
│   │   └── workout_exercises.py
│   │
│   ├── config.py
│   └── __init__.py
│
├── migrations/
├── tests/
│   └── test_api.py
│
├── app.py
├── seed.py
├── Pipfile
├── Pipfile.lock
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YrimuWan-code/Workout_Backend_API.git
cd Workout_Backend_API
```

### 2. Install Pipenv

```bash
pip install pipenv
```

### 3. Install dependencies

```bash
pipenv install --dev
```

### 4. Activate the virtual environment

```bash
pipenv shell
```

## Database Setup

Initialize and apply database migrations:

```bash
flask --app app db upgrade
```

This creates or updates the database using the migration files.

## Seed the Database

To populate the database with sample workouts and exercises, run:

```bash
python seed.py
```

The seed script adds sample records without deleting existing data or creating duplicates.

## Running the Application

Start the Flask development server:

```bash
python app.py
```

The API will be available at:

```text
http://127.0.0.1:5000
```

## API Endpoints

### Workouts

| Method | Endpoint | Description |
|---|---|---|
| POST | `/workouts` | Create a workout |
| GET | `/workouts` | Retrieve all workouts |
| GET | `/workouts/<workout_id>` | Retrieve one workout |
| DELETE | `/workouts/<workout_id>` | Delete a workout |

### Exercises

| Method | Endpoint | Description |
|---|---|---|
| POST | `/exercises` | Create an exercise |
| GET | `/exercises` | Retrieve all exercises |
| GET | `/exercises/<exercise_id>` | Retrieve one exercise |
| DELETE | `/exercises/<exercise_id>` | Delete an exercise |

### Workout Exercises

| Method | Endpoint | Description |
|---|---|---|
| POST | `/workouts/<workout_id>/exercises` | Add an exercise to a workout |

## Example Requests

### Create a Workout

**POST** `/workouts`

```json
{
    "name": "Morning Strength Training",
    "notes": "Full body strength training."
}
```

### Create an Exercise

**POST** `/exercises`

```json
{
    "name": "Push Ups",
    "description": "Upper body strength exercise."
}
```

### Add an Exercise to a Workout

**POST** `/workouts/1/exercises`

For strength exercises:

```json
{
    "workout_id": 1,
    "exercise_id": 1,
    "sets": 3,
    "reps": 15
}
```

For timed exercises:

```json
{
    "workout_id": 1,
    "exercise_id": 2,
    "duration": 60
}
```

An exercise must use either sets and repetitions or duration, not both.

## Validation

The project implements validation at three levels:

1. **Database-level validation:** Check constraints prevent invalid values from being stored.
2. **Model-level validation:** SQLAlchemy model validators enforce valid data.
3. **Schema-level validation:** Marshmallow validates incoming API requests.

Examples of invalid data include:

- Empty workout or exercise names.
- Non-positive sets, repetitions, or duration.
- Missing workout or exercise IDs.
- Providing both strength details and duration.
- Providing neither strength details nor duration.

## Running Tests

Run the automated test suite with:

```bash
pytest -v
```

The tests cover workout endpoints, exercise endpoints, workout-exercise relationships, and validation errors.

## Database Migrations

To create a new migration after changing models:

```bash
flask --app app db migrate -m "describe your changes"
```

Apply migrations:

```bash
flask --app app db upgrade
```

## License

This project was developed for educational purposes.
