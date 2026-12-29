import asyncio

from app.llm.groq_client import generate_response


async def main():
    messages = [
        {
            "role": "system",
            "content": "You are Pranav AI, a professional portfolio assistant."
        },
        {
            "role": "user",
            "content": "Introduce yourself in two sentences."
        }
    ]

    answer = await generate_response(messages)

    print("\nPranav AI Response:")
    print(answer)


if __name__ == "__main__":
    asyncio.run(main())