from datetime import datetime
from extensions import db


class Feedback(db.Model):

    __tablename__ = "feedback"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_name = db.Column(
        db.String(100),
        nullable=False
    )

    rating = db.Column(
        db.Integer,
        nullable=False
    )

    comments = db.Column(
        db.Text,
        nullable=False
    )

    submitted_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )