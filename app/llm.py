
import os
from pathlib import Path
from dotenv import load_dotenv
from litellm import completion
import time
from litellm import ServiceUnavailableError, completion

# Locate .env in the main project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = PROJECT_ROOT / ".env"

# Load environment variables
load_dotenv(dotenv_path=ENV_PATH, override=True)

MODEL_NAME = "gemini/gemini-3.8-flash"



def generate_answer(messages):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError(
            f"GEMINI_API_KEY is missing. Check: {ENV_PATH}"
        )

    max_attempts = 3

    for attempt in range(max_attempts):

        try:
            response = completion(
                model=MODEL_NAME,
                api_key=api_key,
                messages=messages,
                max_tokens=800
            )

            return response.choices[0].message.content

        except ServiceUnavailableError:

            if attempt == max_attempts - 1:
                raise

            wait_time = 2 ** (attempt + 1)

            print(
                f"Gemini temporarily unavailable. "
                f"Retrying in {wait_time} seconds..."
            )

            time.sleep(wait_time)
