from utils.file_handler import FileHandler
from prompts.prompt_template import build_prompt
from services.ai_service import AIService
from services.parser import ResponseParser
from services.report_generator import ReportGenerator


def main():

    print("Reading meeting transcript...\n")

    transcript = FileHandler.read_text("data/sample_transcript.txt")

    print("Building AI prompt...\n")

    prompt = build_prompt(transcript)

    print("Sending transcript to AI...\n")

    response = AIService.generate_response(prompt)

    print("Validating AI response...\n")

    meeting = ResponseParser.parse_response(response)
    print("Saving reports...\n")

    ReportGenerator.save_json(meeting)
    ReportGenerator.save_markdown(meeting)

    print("=" * 60)
    print("MEETING SUMMARY")
    print("=" * 60)

    print(meeting.summary)

    print("\n" + "=" * 60)
    print("DECISIONS")
    print("=" * 60)

    for decision in meeting.decisions:
        print(f"• {decision}")

    print("\n" + "=" * 60)
    print("ACTION ITEMS")
    print("=" * 60)

    for item in meeting.action_items:
        print(
            f"Owner: {item.owner}\n"
            f"Task : {item.task}\n"
            f"Due  : {item.due_date}\n"
        )

    print("=" * 60)
    print("Reports generated successfully!")
    print("=" * 60)
    print("JSON File     : output/summary.json")
    print("Markdown File : output/report.md")

if __name__ == "__main__":
    main()