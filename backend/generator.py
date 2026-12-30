import os

from google import genai
from dotenv import load_dotenv

from retriever import search


load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_answer(query):
    results = search(query)

    context = "\n\n".join(results["documents"][0])

    prompt = f"""
Answer the user's question using only the provided context.

Context:
{context}

Question:
{query}

Answer clearly and concisely.
"""

    interaction = client.interactions.create(
        model="gemini-3.8-flash",
        input=prompt
    )

    return interaction.output_text


if __name__ == "__main__":
    question = "How do access tokens work?"

    answer = generate_answer(question)

    print("\n--- Answer ---")
    print(answer)