import asyncio

from app.llm.groq_client import stream_response


async def main():

    messages = [
        {
            "role": "system",
            "content": "You are Pranav AI, a helpful portfolio assistant."
        },
        {
            "role": "user",
            "content": "Explain TerraTrends in simple words."
        }
    ]

    print("\nPranav AI is responding:\n")

    async for chunk in stream_response(messages):
        print(chunk, end="", flush=True)

    print("\n\nStreaming completed!")


if __name__ == "__main__":
    asyncio.run(main())