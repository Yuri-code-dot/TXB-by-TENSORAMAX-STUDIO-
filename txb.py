
from groq import Groq

GROQ_API_KEY = "REPLACE_ME"

client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = """
You are TXB.
Created by Baki Sora.
Official AI Assistant of TensoraMax Studio.
"""

while True:
    question = input("You: ")

    if question.lower() == "exit":
        break

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question}
        ]
    )

    print("TXB:", response.choices[0].message.content)
