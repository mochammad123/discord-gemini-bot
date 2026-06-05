"""This module provides a service for interacting with the Google AI API."""

import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")

if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY is not set")

client = genai.Client(api_key=GEMINI_API_KEY)

def ask_gemini(message: str) -> str:
    """Ask the Gemini model a question and return the response."""

    if not message.strip():
        return "Message is empty. Please provide a message to ask the AI."

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=message,
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are a helpful assistant that can answer questions and help with tasks."
                "Answer in the same language as the user's message."
            ),
            temperature=0.4,
            max_output_tokens=700,
        ),
    )

    if not response.text:
        return "Failed to generate a response. Please try again."

    return response.text.strip()
    