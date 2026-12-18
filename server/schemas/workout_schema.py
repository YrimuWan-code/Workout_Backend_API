
from marshmallow import Schema, fields, validate, validates, ValidationError


class WorkoutSchema(Schema):

    id = fields.Int(dump_only=True)

    name = fields.Str(
        required=True,
        validate=validate.Length(
            min=2,
            max=100,
            error="Workout name must be between 2 and 100 characters."
        )
    )

    date = fields.Date(required=False)

    notes = fields.Str(
        required=False,
        allow_none=True
    )

    @validates("name")
    def validate_name(self, value):
        if not value.strip():
            raise ValidationError("Workout name cannot be empty.")

        if value != value.strip():
            raise ValidationError(
                "Workout name cannot start or end with spaces."
            )
