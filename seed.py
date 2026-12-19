
from server import create_app, db
from server.models import Workout, Exercise, WorkoutExercise


app = create_app()


def seed_data():
    with app.app_context():

        # Create tables only if they do not already exist
        db.create_all()

        # CREATE WORKOUTS
        morning_workout = Workout.query.filter_by(
            name="Morning Strength Training"
        ).first()

        if morning_workout is None:
            morning_workout = Workout(
                name="Morning Strength Training",
                notes="Full body strength training."
            )
            db.session.add(morning_workout)

        cardio_workout = Workout.query.filter_by(
            name="Cardio Training"
        ).first()

        if cardio_workout is None:
            cardio_workout = Workout(
                name="Cardio Training",
                notes="Cardiovascular endurance exercises."
            )
            db.session.add(cardio_workout)

        # CREATE EXERCISES
        exercise_details = [
            ("Push Ups", "Upper body strength exercise."),
            ("Squats", "Lower body strength exercise."),
            ("Plank", "Core strengthening exercise."),
            ("Running", "Cardiovascular endurance exercise.")
        ]

        exercises = {}

        for name, description in exercise_details:
            exercise = Exercise.query.filter_by(name=name).first()

            if exercise is None:
                exercise = Exercise(
                    name=name,
                    description=description
                )
                db.session.add(exercise)

            exercises[name] = exercise

        # Save records so they have database IDs
        db.session.commit()

        # ADD EXERCISES TO WORKOUTS
        workout_exercises = [
            (morning_workout, exercises["Push Ups"], 3, 15, None),
            (morning_workout, exercises["Squats"], 4, 12, None),
            (morning_workout, exercises["Plank"], None, None, 60),
            (cardio_workout, exercises["Running"], None, None, 1800)
        ]

        for workout, exercise, sets, reps, duration in workout_exercises:

            existing = WorkoutExercise.query.filter_by(
                workout_id=workout.id,
                exercise_id=exercise.id
            ).first()

            if existing is None:
                db.session.add(
                    WorkoutExercise(
                        workout_id=workout.id,
                        exercise_id=exercise.id,
                        sets=sets,
                        reps=reps,
                        duration=duration
                    )
                )

        db.session.commit()

        print("Database seeded successfully!")


if __name__ == "__main__":
    seed_data()
