import asyncio
import httpx


async def main():

    url = "http://127.0.0.1:8000/api/v1/chat/stream"

    payload = {
        "question": "What is TerraTrends?"
    }

    async with httpx.AsyncClient(timeout=None) as client:

        async with client.stream(
            "POST",
            url,
            json=payload
        ) as response:

            print("Status:", response.status_code)

            async for line in response.aiter_lines():
                if line:
                    print(line, flush=True)


if __name__ == "__main__":
    asyncio.run(main())