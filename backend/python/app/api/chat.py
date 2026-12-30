import json

from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.schemas.request import ChatRequest
from app.schemas.response import ChatResponse

from app.llm.groq_client import stream_response
from app.rag.vector_store import get_qdrant_client
from app.rag.retriever import retrieve_chunks


router = APIRouter()


# Existing endpoint — preserve for now
@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    return ChatResponse(
        success=True,
        conversation_id=request.conversation_id,
        answer=f"Pranav AI received your question: {request.question}",
        agent="mock_agent"
    )


# New streaming endpoint
@router.post("/chat/stream")
async def chat_stream(request: ChatRequest):

    async def generate():

        client = get_qdrant_client()

        try:
            # Step 1: Retrieve relevant knowledge
            results = retrieve_chunks(
                client=client,
                question=request.question,
                limit=3
            )

        finally:
            client.close()

        # Step 2: Prepare retrieved context
        context = "\n\n".join(
            result["text"] for result in results
        )

        messages = [
            {
                "role": "system",
                "content": f"""
You are Pranav AI, a professional portfolio assistant.

Answer the visitor using the supplied knowledge context.

Rules:
- Use only information supported by the context.
- Do not invent personal details, achievements or experience.
- If the answer is unavailable, say so clearly.
- Give clear, natural and professional answers.

KNOWLEDGE CONTEXT:
{context}
"""
            },
            {
                "role": "user",
                "content": request.question
            }
        ]

        # Step 3: Stream the answer from Groq
        async for token in stream_response(messages):

            yield f"data: {json.dumps({'token': token})}\n\n"

        # Step 4: Notify frontend that generation is complete
        yield "data: [DONE]\n\n"

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
        }
    )