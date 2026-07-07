import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    SECRET_KEY = "meeting_notes_secret"

    SQLALCHEMY_DATABASE_URI = "sqlite:///meeting_ai.db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False