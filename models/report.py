from datetime import datetime
from extensions import db


class Report(db.Model):

    __tablename__ = "reports"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    transcript = db.Column(
        db.Text,
        nullable=False
    )

    summary = db.Column(
        db.Text,
        nullable=False
    )

    decisions = db.Column(
        db.Text,
        nullable=False
    )

    action_items = db.Column(
        db.Text,
        nullable=False
    )

    generated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # Relationship with User
    user = db.relationship(
        "User",
        backref="generated_reports"
    )