
from app.llm import generate_answer

messages = [
    {
        "role": "user",
        "content": "Explain artificial intelligence in simple words."
    }
]

try:
    answer = generate_answer(messages)
    print("\nGemini response:")
    print(answer)

except Exception as error:
    print("\nGemini connection failed:")
    print(type(error).__name__)
    print(str(error))
