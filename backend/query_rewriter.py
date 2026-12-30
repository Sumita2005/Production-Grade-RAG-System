
import os

from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(timeout=20000)
)


def rewrite_query(query: str) -> list[str]:
    """Generate retrieval-friendly search queries."""

    prompt = f"""
Rewrite this question into up to 2 alternative search queries
for technical documentation.

Preserve the original meaning and technical terms.
Return only the alternative queries, one per line.
Do not include numbering or explanations.

Question: {query}
"""

    try:
        response = client.interactions.create(
            model="gemini-3.8-flash",
            input=prompt,
            
        )

        queries = [query]

        for line in response.output_text.splitlines():
            item = line.strip().lstrip("-•0123456789. ").strip()

            if item and item.lower() not in {
                q.lower() for q in queries
            }:
                queries.append(item)

        return queries[:3]

    except Exception as error:
        print(f"Query rewriting failed: {error}")
        return [query]
