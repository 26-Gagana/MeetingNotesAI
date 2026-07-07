from pydantic import BaseModel
from typing import List


class ActionItem(BaseModel):
    """
    Represents a single action item extracted from the meeting.
    """

    owner: str
    task: str
    due_date: str


class MeetingResponse(BaseModel):
    """
    Represents the complete AI response.
    """

    summary: str
    decisions: List[str]
    action_items: List[ActionItem]