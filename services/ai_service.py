from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Read API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file.")

# Create Groq client
client = Groq(api_key=api_key)


class AIService:
    """
    Handles communication with the Groq API.
    """

    @staticmethod
    def generate_response(prompt: str) -> str:

        try:
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an intelligent meeting assistant."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0
            )

            return response.choices[0].message.content

        except Exception as e:
            print(f"Error communicating with Groq API: {e}")
            return ""