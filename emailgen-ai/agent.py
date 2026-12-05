
from google import genai
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def generate_email(user_input, tone):

    prompt = f"""
    {SYSTEM_PROMPT}

    User Request: {user_input}

    Required Tone: {tone}

    Generate a complete email with a suitable subject.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text
