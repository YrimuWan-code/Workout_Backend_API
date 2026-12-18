
"""add workout exercise check constraints

Revision ID: aac5817ade21
Revises: cc7ec3dbe2a7
Create Date: 2026-12-18 17:54:09.967827

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'aac5817ade21'
down_revision = 'cc7ec3dbe2a7'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table("workout_exercises") as batch_op:
        batch_op.create_check_constraint(
            "check_sets_positive",
            "sets IS NULL OR sets > 0"
        )

        batch_op.create_check_constraint(
            "check_reps_positive",
            "reps IS NULL OR reps > 0"
        )

        batch_op.create_check_constraint(
            "check_duration_positive",
            "duration IS NULL OR duration > 0"
        )

        batch_op.create_check_constraint(
            "check_sets_reps_together",
            "(sets IS NULL AND reps IS NULL) OR "
            "(sets IS NOT NULL AND reps IS NOT NULL)"
        )

        batch_op.create_check_constraint(
            "check_exercise_details",
            "(sets IS NOT NULL AND reps IS NOT NULL AND duration IS NULL) "
            "OR "
            "(sets IS NULL AND reps IS NULL AND duration IS NOT NULL)"
        )


def downgrade():
    with op.batch_alter_table("workout_exercises") as batch_op:
        batch_op.drop_constraint(
            "check_exercise_details",
            type_="check"
        )

        batch_op.drop_constraint(
            "check_sets_reps_together",
            type_="check"
        )

        batch_op.drop_constraint(
            "check_duration_positive",
            type_="check"
        )

        batch_op.drop_constraint(
            "check_reps_positive",
            type_="check"
        )

        batch_op.drop_constraint(
            "check_sets_positive",
            type_="check"
        )
