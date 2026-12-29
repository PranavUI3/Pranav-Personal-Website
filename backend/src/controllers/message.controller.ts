import type { Request, Response } from "express";
import { prisma } from "../config/prisma.js";
import { generateAIResponse } from "../services/ai.service.js";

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

    // 4. Save user's message in MySQL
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

    // 6. Save assistant's response in MySQL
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
