import pytest

from server import create_app, db


@pytest.fixture
def app():
    app = create_app()

    app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
    })

    with app.app_context():
        db.create_all()

        yield app

        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


# WORKOUT TESTS

def test_create_workout(client):
    response = client.post("/workouts", json={
        "name": "Morning Workout",
        "notes": "Full body training"
    })

    assert response.status_code == 201
    assert response.json["name"] == "Morning Workout"


def test_get_workouts(client):
    client.post("/workouts", json={
        "name": "Morning Workout"
    })

    response = client.get("/workouts")

    assert response.status_code == 200
    assert len(response.json) == 1


def test_get_single_workout(client):
    create_response = client.post("/workouts", json={
        "name": "Morning Workout"
    })

    workout_id = create_response.json["id"]

    response = client.get(f"/workouts/{workout_id}")

    assert response.status_code == 200
    assert response.json["name"] == "Morning Workout"


def test_delete_workout(client):
    create_response = client.post("/workouts", json={
        "name": "Morning Workout"
    })

    workout_id = create_response.json["id"]

    response = client.delete(f"/workouts/{workout_id}")

    assert response.status_code == 200


# EXERCISE TESTS

def test_create_exercise(client):
    response = client.post("/exercises", json={
        "name": "Push Ups",
        "description": "Upper body exercise"
    })

    assert response.status_code == 201
    assert response.json["name"] == "Push Ups"


def test_get_exercises(client):
    client.post("/exercises", json={
        "name": "Push Ups"
    })

    response = client.get("/exercises")

    assert response.status_code == 200
    assert len(response.json) == 1


def test_get_single_exercise(client):
    create_response = client.post("/exercises", json={
        "name": "Push Ups"
    })

    exercise_id = create_response.json["id"]

    response = client.get(f"/exercises/{exercise_id}")

    assert response.status_code == 200
    assert response.json["name"] == "Push Ups"


def test_delete_exercise(client):
    create_response = client.post("/exercises", json={
        "name": "Push Ups"
    })

    exercise_id = create_response.json["id"]

    response = client.delete(f"/exercises/{exercise_id}")

    assert response.status_code == 200


# WORKOUT EXERCISE TESTS

def test_add_exercise_to_workout(client):
    workout = client.post("/workouts", json={
        "name": "Morning Workout"
    })

    exercise = client.post("/exercises", json={
        "name": "Push Ups"
    })

    response = client.post(
        f"/workouts/{workout.json['id']}/exercises",
        json={
            "workout_id": workout.json["id"],
            "exercise_id": exercise.json["id"],
            "sets": 3,
            "reps": 15
        }
    )

    assert response.status_code == 201
    assert response.json["sets"] == 3
    assert response.json["reps"] == 15


def test_add_duration_exercise_to_workout(client):
    workout = client.post("/workouts", json={
        "name": "Morning Workout"
    })

    exercise = client.post("/exercises", json={
        "name": "Plank"
    })

    response = client.post(
        f"/workouts/{workout.json['id']}/exercises",
        json={
            "workout_id": workout.json["id"],
            "exercise_id": exercise.json["id"],
            "duration": 60
        }
    )

    assert response.status_code == 201
    assert response.json["duration"] == 60


def test_reject_invalid_exercise_details(client):
    workout = client.post("/workouts", json={
        "name": "Morning Workout"
    })

    exercise = client.post("/exercises", json={
        "name": "Push Ups"
    })

    response = client.post(
        f"/workouts/{workout.json['id']}/exercises",
        json={
            "workout_id": workout.json["id"],
            "exercise_id": exercise.json["id"],
            "sets": 3,
            "reps": 15,
            "duration": 60
        }
    )

    assert response.status_code == 400