import os
from pathlib import Path

from dotenv import load_dotenv
from groq import AsyncGroq

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing from .env")

if not GROQ_MODEL:
    raise ValueError("GROQ_MODEL is missing from .env")

client = AsyncGroq(api_key=GROQ_API_KEY)


async def generate_response(
    messages: list[dict[str, str]],
    temperature: float = 0.3,
) -> str:

    response = await client.chat.completions.create(
        model=GROQ_MODEL,
        messages=messages,
        temperature=temperature,
    )

    return response.choices[0].message.content or ""


async def stream_response(
    messages: list[dict[str, str]],
    temperature: float = 0.3,
):
    stream = await client.chat.completions.create(
        model=GROQ_MODEL,
        messages=messages,
        temperature=temperature,
        stream=True,
    )

    async for chunk in stream:
        content = chunk.choices[0].delta.content

        if content:
            yield content