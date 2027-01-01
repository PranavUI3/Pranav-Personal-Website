import type { Request, Response } from "express";
import { prisma } from "../config/prisma.js";
import {
  generateAIResponse,
  streamAIResponse,
} from "../services/ai.service.js";

export const createMessage = async (req: Request, res: Response) => {
  try {
    const conversationId = Number(req.params.id);
    const { content } = req.body;

    // 1. Validate conversation ID
    if (!Number.isInteger(conversationId) || conversationId <= 0) {
      res.status(400).json({
        success: false,
        message: "Invalid conversation ID",
      });
      return;
    }

    // 2. Validate message content
    if (typeof content !== "string" || !content.trim()) {
      res.status(400).json({
        success: false,
        message: "Message content is required",
      });
      return;
    }

    // 3. Check whether conversation exists
    const conversation = await prisma.conversation.findUnique({
      where: { id: conversationId },
    });

    if (!conversation) {
      res.status(404).json({
        success: false,
        message: "Conversation not found",
      });
      return;
    }

    // 4. Save user's message in PostgreSQL
    const userMessage = await prisma.message.create({
      data: {
        conversationId,
        role: "USER",
        content: content.trim(),
      },
    });

    // 5. Send question to Python AI service
    let aiResponse;

    try {
      aiResponse = await generateAIResponse({
        question: content.trim(),
        conversation_id: String(conversationId),
      });
    } catch (error) {
      console.error("AI service error:", error);

      res.status(502).json({
        success: false,
        message: "AI service is currently unavailable",
        data: {
          userMessage,
        },
      });
      return;
    }

    // 6. Save assistant's response in PostgreSQL
    const assistantMessage = await prisma.message.create({
      data: {
        conversationId,
        role: "ASSISTANT",
        content: aiResponse.answer,
      },
    });

    // 7. Return both messages to frontend
    res.status(201).json({
      success: true,
      message: "Conversation updated successfully",
      data: {
        userMessage,
        assistantMessage,
      },
    });
  } catch (error) {
    console.error("Create message error:", error);

    res.status(500).json({
      success: false,
      message: "Failed to process message",
    });
  }
};

export const createMessageStream = async (req: Request, res: Response) => {
  try {
    const conversationId = Number(req.params.id);
    const { content } = req.body;

    // 1. Validate conversation ID
    if (!Number.isInteger(conversationId) || conversationId <= 0) {
      res.status(400).json({
        success: false,
        message: "Invalid conversation ID",
      });
      return;
    }

    // 2. Validate message content
    if (typeof content !== "string" || !content.trim()) {
      res.status(400).json({
        success: false,
        message: "Message content is required",
      });
      return;
    }

    // 3. Check conversation
    const conversation = await prisma.conversation.findUnique({
      where: { id: conversationId },
    });

    if (!conversation) {
      res.status(404).json({
        success: false,
        message: "Conversation not found",
      });
      return;
    }

    // 4. Save user message
    const userMessage = await prisma.message.create({
      data: {
        conversationId,
        role: "USER",
        content: content.trim(),
      },
    });

    // 5. Connect to FastAPI streaming endpoint
    let aiResponse: globalThis.Response;

    try {
      aiResponse = await streamAIResponse({
        question: content.trim(),
        conversation_id: String(conversationId),
      });
    } catch (error) {
      console.error("AI streaming connection error:", error);

      res.status(502).json({
        success: false,
        message: "AI streaming service is unavailable",
        data: { userMessage },
      });
      return;
    }

    // 6. Configure SSE response
    res.status(200);
    res.setHeader("Content-Type", "text/event-stream");
    res.setHeader("Cache-Control", "no-cache, no-transform");
    res.setHeader("Connection", "keep-alive");
    res.flushHeaders();

    const reader = aiResponse.body!.getReader();
    const decoder = new TextDecoder();

    let buffer = "";
    let assistantAnswer = "";

    try {
      while (true) {
        const { done, value } = await reader.read();

        if (done) break;

        buffer += decoder.decode(value, { stream: true });

        const events = buffer.split(/\r?\n\r?\n/);
        buffer = events.pop() ?? "";

        for (const event of events) {
          const dataLine = event
            .split(/\r?\n/)
            .find((line) => line.startsWith("data:"));

          if (!dataLine) continue;

          const data = dataLine.slice(5).trim();

          if (data === "[DONE]") continue;

          try {
            const parsed = JSON.parse(data);

            if (parsed.token) {
              assistantAnswer += parsed.token;

              res.write(
                `data: ${JSON.stringify({
                  token: parsed.token,
                })}\n\n`,
              );
            }

            if (parsed.error) {
              throw new Error(parsed.error);
            }
          } catch (error) {
            if (error instanceof SyntaxError) continue;
            throw error;
          }
        }
      }

      // 7. Save complete assistant response
      if (!assistantAnswer) {
        throw new Error("AI returned an empty response");
      }

      const assistantMessage = await prisma.message.create({
        data: {
          conversationId,
          role: "ASSISTANT",
          content: assistantAnswer,
        },
      });

      // 8. Notify frontend
      res.write(
        `data: ${JSON.stringify({
          done: true,
          messageId: assistantMessage.id,
        })}\n\n`,
      );

      res.end();
    } catch (error) {
      console.error("Streaming processing error:", error);

      if (!res.destroyed) {
        res.write(
          `data: ${JSON.stringify({
            error: "Failed to complete AI response",
          })}\n\n`,
        );

        res.end();
      }
    } finally {
      reader.releaseLock();
    }
  } catch (error) {
    console.error("Create message stream error:", error);

    if (!res.headersSent) {
      res.status(500).json({
        success: false,
        message: "Failed to process streaming message",
      });
    }
  }
};

export const getMessages = async (req: Request, res: Response) => {
  try {
    const conversationId = Number(req.params.id);

    // Validate conversation ID
    if (!Number.isInteger(conversationId) || conversationId <= 0) {
      res.status(400).json({
        success: false,
        message: "Invalid conversation ID",
      });
      return;
    }

    // Check whether conversation exists
    const conversation = await prisma.conversation.findUnique({
      where: { id: conversationId },
    });

    if (!conversation) {
      res.status(404).json({
        success: false,
        message: "Conversation not found",
      });
      return;
    }

    // Retrieve all messages
    const messages = await prisma.message.findMany({
      where: { conversationId },
      orderBy: {
        createdAt: "asc",
      },
    });

    res.status(200).json({
      success: true,
      count: messages.length,
      data: messages,
    });
  } catch (error) {
    console.error("Get messages error:", error);

    res.status(500).json({
      success: false,
      message: "Failed to retrieve messages",
    });
  }
};

export const deleteMessages = async (req: Request, res: Response) => {
  try {
    const conversationId = Number(req.params.id);

    if (!Number.isInteger(conversationId) || conversationId <= 0) {
      res.status(400).json({
        success: false,
        message: "Invalid conversation ID",
      });
      return;
    }

    const conversation = await prisma.conversation.findUnique({
      where: { id: conversationId },
    });

    if (!conversation) {
      res.status(404).json({
        success: false,
        message: "Conversation not found",
      });
      return;
    }

    const result = await prisma.message.deleteMany({
      where: { conversationId },
    });

    res.status(200).json({
      success: true,
      message: "Messages deleted successfully",
      deletedCount: result.count,
    });
  } catch (error) {
    console.error("Delete messages error:", error);

    res.status(500).json({
      success: false,
      message: "Failed to delete messages",
    });
  }
};
