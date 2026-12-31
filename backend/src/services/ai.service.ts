interface ChatRequest {
  question: string;
  conversation_id?: string;
}

interface ChatResponse {
  success: boolean;
  conversation_id: string | null;
  answer: string;
  agent: string | null;
}

const AI_SERVICE_URL = process.env.PYTHON_AI_SERVICE_URL;

export const generateAIResponse = async (
  data: ChatRequest,
): Promise<ChatResponse> => {
  if (!AI_SERVICE_URL) {
    throw new Error("Python AI service URL is not configured");
  }

  const response = await fetch(`${AI_SERVICE_URL}/api/v1/chat`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  });

  if (!response.ok) {
    throw new Error(`Python AI service error: ${response.status}`);
  }

  const result = (await response.json()) as ChatResponse;

  return result;
};

export const streamAIResponse = async (
  data: ChatRequest,
): Promise<Response> => {
  if (!AI_SERVICE_URL) {
    throw new Error("Python AI service URL is not configured");
  }

  const response = await fetch(`${AI_SERVICE_URL}/api/v1/chat/stream`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "text/event-stream",
    },
    body: JSON.stringify(data),
  });

  if (!response.ok || !response.body) {
    throw new Error(`Python AI streaming error: ${response.status}`);
  }

  return response;
};