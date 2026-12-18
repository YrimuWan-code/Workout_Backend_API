from marshmallow import Schema, fields, validate, validates, ValidationError


class ExerciseSchema(Schema):

    id = fields.Int(dump_only=True)

    name = fields.Str(
        required=True,
        validate=validate.Length(
            min=2,
            max=100,
            error="Exercise name must be between 2 and 100 characters."
        )
    )

    description = fields.Str(
        required=False,
        allow_none=True
    )

    @validates("name")
    def validate_name(self, value):
        if not value.strip():
            raise ValidationError("Exercise name cannot be empty.")

        if value != value.strip():
            raise ValidationError(
                "Exercise name cannot start or end with spaces."
            )