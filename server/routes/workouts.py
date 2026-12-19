
from flask import Blueprint, request, jsonify
from marshmallow import ValidationError

from server import db
from server.models import Workout
from server.schemas import WorkoutSchema


workouts_bp = Blueprint("workouts", __name__)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)


# CREATE A WORKOUT
@workouts_bp.route("/workouts", methods=["POST"])
def create_workout():
    try:
        data = workout_schema.load(request.get_json())

        workout = Workout(**data)

        db.session.add(workout)
        db.session.commit()

        return jsonify(workout_schema.dump(workout)), 201

    except ValidationError as error:
        return jsonify({"errors": error.messages}), 400


# GET ALL WORKOUTS
@workouts_bp.route("/workouts", methods=["GET"])
def get_workouts():
    workouts = Workout.query.all()

    return jsonify(workouts_schema.dump(workouts)), 200


# GET ONE WORKOUT
@workouts_bp.route("/workouts/<int:workout_id>", methods=["GET"])
def get_workout(workout_id):
    workout = db.session.get(Workout, workout_id)

    if workout is None:
        return jsonify({"error": "Workout not found."}), 404

    return jsonify(workout_schema.dump(workout)), 200


# DELETE A WORKOUT
@workouts_bp.route("/workouts/<int:workout_id>", methods=["DELETE"])
def delete_workout(workout_id):
    workout = db.session.get(Workout, workout_id)

    if workout is None:
        return jsonify({"error": "Workout not found."}), 404

    db.session.delete(workout)
    db.session.commit()

    return jsonify({"message": "Workout deleted successfully."}), 200
