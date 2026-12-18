
from sqlalchemy.orm import validates

from server import db


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(100),
        nullable=False,
        unique=True
    )

    description = db.Column(db.Text, nullable=True)

    # An exercise can belong to many workouts
    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan"
    )

    @validates("name")
    def validate_name(self, key, value):
        if not isinstance(value, str):
            raise ValueError("Exercise name must be text.")

        value = value.strip()

        if not value:
            raise ValueError("Exercise name cannot be empty.")

        if len(value) > 100:
            raise ValueError("Exercise name cannot exceed 100 characters.")

        return value

    def __repr__(self):
        return f"<Exercise {self.name}>"
