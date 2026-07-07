from datetime import datetime
from extensions import db


class Download(db.Model):

    __tablename__ = "downloads"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    report_id = db.Column(
        db.Integer,
        db.ForeignKey("reports.id"),
        nullable=False
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    file_type = db.Column(
        db.String(20),
        nullable=False
    )

    downloaded_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )