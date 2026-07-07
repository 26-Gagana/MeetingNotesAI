from models.schemas import MeetingResponse
from utils.file_handler import FileHandler


class ReportGenerator:
    """
    Generates JSON and Markdown reports.
    """

    @staticmethod
    def save_json(meeting: MeetingResponse):
        """
        Save meeting data as JSON.
        """

        data = meeting.model_dump()

        FileHandler.write_json(
            data,
            "output/summary.json"
        )

    @staticmethod
    def save_markdown(meeting: MeetingResponse):
        """
        Generate a Markdown report.
        """

        markdown = f"""# Meeting Summary

{meeting.summary}

---

# Decisions

"""

        for decision in meeting.decisions:
            markdown += f"- {decision}\n"

        markdown += "\n---\n\n"

        markdown += "# Action Items\n\n"

        markdown += "| Owner | Task | Due Date |\n"
        markdown += "|-------|------|----------|\n"

        for item in meeting.action_items:
            markdown += (
                f"| {item.owner} | "
                f"{item.task} | "
                f"{item.due_date} |\n"
            )

        FileHandler.write_markdown(
            markdown,
            "output/report.md"
        )