from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError

from server import db
from server.models import Exercise
from server.schemas import ExerciseSchema


exercises_bp = Blueprint("exercises", __name__)

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)


# CREATE AN EXERCISE
@exercises_bp.route("/exercises", methods=["POST"])
def create_exercise():
    try:
        data = exercise_schema.load(request.get_json())

        exercise = Exercise(**data)

        db.session.add(exercise)
        db.session.commit()

        return jsonify(exercise_schema.dump(exercise)), 201

    except ValidationError as error:
        return jsonify({"errors": error.messages}), 400

    except IntegrityError:
        db.session.rollback()
        return jsonify({
            "error": "An exercise with this name already exists."
        }), 409


# GET ALL EXERCISES
@exercises_bp.route("/exercises", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.all()

    return jsonify(exercises_schema.dump(exercises)), 200


# GET ONE EXERCISE
@exercises_bp.route("/exercises/<int:exercise_id>", methods=["GET"])
def get_exercise(exercise_id):
    exercise = db.session.get(Exercise, exercise_id)

    if exercise is None:
        return jsonify({"error": "Exercise not found."}), 404

    return jsonify(exercise_schema.dump(exercise)), 200


# DELETE AN EXERCISE
@exercises_bp.route("/exercises/<int:exercise_id>", methods=["DELETE"])
def delete_exercise(exercise_id):
    exercise = db.session.get(Exercise, exercise_id)

    if exercise is None:
        return jsonify({"error": "Exercise not found."}), 404

    db.session.delete(exercise)
    db.session.commit()

    return jsonify({
        "message": "Exercise deleted successfully."
    }), 200