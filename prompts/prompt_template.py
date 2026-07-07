"""
Prompt template for Meeting Notes to Action Items AI project.
This module creates the prompt sent to the LLM.
"""


def build_prompt(transcript: str) -> str:
    """
    Builds a prompt instructing the AI to summarize the meeting and
    extract structured action items.

    Args:
        transcript (str): Meeting transcript.

    Returns:
        str: Complete prompt for the AI model.
    """

    prompt = f"""
You are an intelligent Meeting Assistant.

Your task is to analyze the meeting transcript and return ONLY valid JSON.

Instructions:

1. Write a concise meeting summary (3-5 sentences).

2. Extract all important decisions discussed.

3. Extract every action item.

For each action item include:
- owner
- task
- due_date

If owner is not mentioned, use:
"Not Specified"

If due date is not mentioned, use:
"Not Specified"

Return ONLY the following JSON structure.

{{
    "summary": "string",

    "decisions": [
        "decision 1",
        "decision 2"
    ],

    "action_items": [
        {{
            "owner": "string",
            "task": "string",
            "due_date": "string"
        }}
    ]
}}

Do NOT write explanations.

Do NOT use markdown.

Do NOT wrap JSON inside triple backticks.

Meeting Transcript:

----------------------------

{transcript}

----------------------------
"""

    return prompt