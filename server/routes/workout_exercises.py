from flask import Blueprint, request, jsonify
from marshmallow import ValidationError

from server import db
from server.models import Workout, Exercise, WorkoutExercise
from server.schemas import WorkoutExerciseSchema


workout_exercises_bp = Blueprint(
    "workout_exercises",
    __name__
)

workout_exercise_schema = WorkoutExerciseSchema()


# ADD AN EXERCISE TO A WORKOUT
@workout_exercises_bp.route(
    "/workouts/<int:workout_id>/exercises",
    methods=["POST"]
)
def add_exercise_to_workout(workout_id):

    try:
        data = workout_exercise_schema.load(request.get_json())

        # Check whether the workout exists
        workout = db.session.get(Workout, workout_id)

        if workout is None:
            return jsonify({
                "error": "Workout not found."
            }), 404

        # Ensure the workout ID in the URL matches the request body
        if data["workout_id"] != workout_id:
            return jsonify({
                "error": "Workout ID in the URL does not match the request body."
            }), 400

        # Check whether the exercise exists
        exercise = db.session.get(
            Exercise,
            data["exercise_id"]
        )

        if exercise is None:
            return jsonify({
                "error": "Exercise not found."
            }), 404

        # Create the workout-exercise relationship
        workout_exercise = WorkoutExercise(**data)

        db.session.add(workout_exercise)
        db.session.commit()

        return jsonify(
            workout_exercise_schema.dump(workout_exercise)
        ), 201

    except ValidationError as error:
        return jsonify({
            "errors": error.messages
        }), 400