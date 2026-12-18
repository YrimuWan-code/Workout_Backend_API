
from datetime import date

from sqlalchemy.orm import validates

from server import db


class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(100),
        nullable=False
    )

    date = db.Column(
        db.Date,
        nullable=False,
        default=date.today
    )

    notes = db.Column(db.Text, nullable=True)

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan"
    )

    @validates("name")
    def validate_name(self, key, value):
        if not isinstance(value, str):
            raise ValueError("Workout name must be text.")

        value = value.strip()

        if not value:
            raise ValueError("Workout name cannot be empty.")

        if len(value) > 100:
            raise ValueError("Workout name cannot exceed 100 characters.")

        return value

    def __repr__(self):
        return f"<Workout {self.name}>"
