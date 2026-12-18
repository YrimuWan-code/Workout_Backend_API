
from server import db
from sqlalchemy import CheckConstraint, event
from sqlalchemy.orm import validates


class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"

    __table_args__ = (
        CheckConstraint(
            "sets IS NULL OR sets > 0",
            name="check_sets_positive"
        ),
        CheckConstraint(
            "reps IS NULL OR reps > 0",
            name="check_reps_positive"
        ),
        CheckConstraint(
            "duration IS NULL OR duration > 0",
            name="check_duration_positive"
        ),
        CheckConstraint(
            "(sets IS NULL AND reps IS NULL) OR "
            "(sets IS NOT NULL AND reps IS NOT NULL)",
            name="check_sets_reps_together"
        ),
        CheckConstraint(
            "(sets IS NOT NULL AND reps IS NOT NULL AND duration IS NULL) "
            "OR "
            "(sets IS NULL AND reps IS NULL AND duration IS NOT NULL)",
            name="check_exercise_details"
        )
    )

    id = db.Column(db.Integer, primary_key=True)

    workout_id = db.Column(
        db.Integer,
        db.ForeignKey("workouts.id"),
        nullable=False
    )

    exercise_id = db.Column(
        db.Integer,
        db.ForeignKey("exercises.id"),
        nullable=False
    )

    sets = db.Column(db.Integer, nullable=True)
    reps = db.Column(db.Integer, nullable=True)
    duration = db.Column(db.Integer, nullable=True)

    workout = db.relationship(
        "Workout",
        back_populates="workout_exercises"
    )

    exercise = db.relationship(
        "Exercise",
        back_populates="workout_exercises"
    )

    @validates("sets", "reps", "duration")
    def validate_positive_values(self, key, value):
        if value is not None:
            if not isinstance(value, int) or isinstance(value, bool):
                raise ValueError(
                    f"{key.capitalize()} must be an integer."
                )

            if value <= 0:
                raise ValueError(
                    f"{key.capitalize()} must be greater than zero."
                )

        return value

    def __repr__(self):
        return f"<WorkoutExercise {self.id}>"


@event.listens_for(WorkoutExercise, "before_insert")
@event.listens_for(WorkoutExercise, "before_update")
def validate_exercise_details(mapper, connection, target):

    has_sets_and_reps = (
        target.sets is not None and target.reps is not None
    )

    has_duration = target.duration is not None

    if has_sets_and_reps and has_duration:
        raise ValueError(
            "An exercise cannot have both sets/reps and duration."
        )

    if not has_sets_and_reps and not has_duration:
        raise ValueError(
            "Provide either sets and reps or duration."
        )
