import json
import traceback
from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.graph.builder import graph, streaming_graph
from app.schemas.request import ChatRequest
from app.schemas.response import ChatResponse


router = APIRouter()


# LangGraph-powered chat endpoint
@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    initial_state = {
        "question": request.question,
        "conversation_id": request.conversation_id,
        "intent": None,
        "selected_agents": [],
        "agent_results": [],
        "final_answer": None,
    }

    # Execute the multi-agent workflow
    result = await graph.ainvoke(initial_state)

    answer = result.get("final_answer")

    if not answer:
        answer = "I'm sorry, I couldn't generate a response. Please try again."

    selected_agents = result.get("selected_agents") or []

    return ChatResponse(
        success=True,
        conversation_id=request.conversation_id,
        answer=answer,
        agent=", ".join(selected_agents) if selected_agents else "fallback",
    )


# LangGraph-powered streaming endpoint
@router.post("/chat/stream")
async def chat_stream(request: ChatRequest):

    async def generate():

        initial_state = {
            "question": request.question,
            "conversation_id": request.conversation_id,
            "intent": None,
            "selected_agents": [],
            "agent_results": [],
            "final_answer": None,
        }

        final_answer = ""
        streamed_answer = ""

        try:
            async for mode, chunk in streaming_graph.astream(
                initial_state,
                stream_mode=["custom", "updates"],
            ):

                # Receive progressive tokens from aggregator
                if mode == "custom":

                    token = chunk.get("token", "")

                    if token:
                        streamed_answer += token

                        yield (
                            f"data: {json.dumps({'token': token})}\n\n"
                        )

                # Capture completed graph state
                elif mode == "updates":

                    for node_update in chunk.values():

                        if isinstance(node_update, dict):
                            answer = node_update.get("final_answer")

                            if answer:
                                final_answer = answer

            # Handle fallback or responses without streamed tokens
            if not streamed_answer and final_answer:

                yield (
                    f"data: {json.dumps({'token': final_answer})}\n\n"
                )

            yield "data: [DONE]\n\n"

        except Exception as error:
            print(f"Streaming error: {error}")
            traceback.print_exc()
            yield (f"data: {json.dumps({'error': 'AI response generation failed.'})}\n\n")

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
        }
    )