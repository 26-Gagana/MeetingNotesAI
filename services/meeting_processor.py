from prompts.prompt_template import build_prompt
from services.ai_service import AIService
from services.parser import ResponseParser
from services.report_generator import ReportGenerator


def process_transcript(transcript: str):
    """
    Process a meeting transcript and return a validated MeetingResponse object.
    """

    prompt = build_prompt(transcript)

    response = AIService.generate_response(prompt)

    meeting = ResponseParser.parse_response(response)

    # Save reports
    ReportGenerator.save_json(meeting)
    ReportGenerator.save_markdown(meeting)

    return meeting