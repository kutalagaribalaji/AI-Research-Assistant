
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.llm import generate_answer

messages = [
    {
        "role": "user",
        "content": "Reply with: Gemini connection successful!"
    }
]

answer = generate_answer(messages)

print("\nGemini response:")
print(answer)
    