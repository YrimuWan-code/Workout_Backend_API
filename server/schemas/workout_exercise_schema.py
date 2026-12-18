
from marshmallow import (
    Schema,
    fields,
    validate,
    validates_schema,
    ValidationError
)


class WorkoutExerciseSchema(Schema):

    id = fields.Int(dump_only=True)

    workout_id = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )

    exercise_id = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )

    sets = fields.Int(
        required=False,
        allow_none=True,
        load_default=None,
        validate=validate.Range(min=1)
    )

    reps = fields.Int(
        required=False,
        allow_none=True,
        load_default=None,
        validate=validate.Range(min=1)
    )

    duration = fields.Int(
        required=False,
        allow_none=True,
        load_default=None,
        validate=validate.Range(min=1)
    )

    @validates_schema
    def validate_exercise_details(self, data, **kwargs):

        has_sets_and_reps = (
            data.get("sets") is not None
            and data.get("reps") is not None
        )

        has_duration = data.get("duration") is not None

        if has_sets_and_reps and has_duration:
            raise ValidationError(
                "An exercise cannot have both sets/reps and duration."
            )

        if not has_sets_and_reps and not has_duration:
            raise ValidationError(
                "Provide either sets and reps or duration."
            )
