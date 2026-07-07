import json
from models.schemas import MeetingResponse


class ResponseParser:
    """
    Parses and validates the AI response.
    """

    @staticmethod
    def parse_response(response: str) -> MeetingResponse:
        """
        Converts JSON string into a validated MeetingResponse object.
        """

        try:
            data = json.loads(response)

            return MeetingResponse.model_validate(data)

        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON received from AI.\n{e}")

        except Exception as e:
            raise ValueError(f"Validation Error:\n{e}")