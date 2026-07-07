from pathlib import Path
import json


class FileHandler:
    """
    Handles reading and writing files for the project.
    """

    @staticmethod
    def read_text(file_path: str) -> str:
        """
        Read a text file and return its contents.
        """
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"{file_path} does not exist.")

        return path.read_text(encoding="utf-8")

    @staticmethod
    def write_json(data: dict, file_path: str):
        """
        Save dictionary as JSON.
        """
        path = Path(file_path)

        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    @staticmethod
    def write_markdown(content: str, file_path: str):
        """
        Save Markdown report.
        """
        path = Path(file_path)

        path.parent.mkdir(parents=True, exist_ok=True)

        path.write_text(content, encoding="utf-8")