import type { Request, Response } from "express";
import { prisma } from "../config/prisma.js";

export const createMessage = async (req: Request, res: Response) => {
  try {
    const conversationId = Number(req.params.id);
    const { content } = req.body;

    // Validate conversation ID
    if (!Number.isInteger(conversationId) || conversationId <= 0) {
      res.status(400).json({
        success: false,
        message: "Invalid conversation ID",
      });
      return;
    }

    // Validate message content
    if (typeof content !== "string" || !content.trim()) {
      res.status(400).json({
        success: false,
        message: "Message content is required",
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

    // Save message
    const message = await prisma.message.create({
      data: {
        conversationId,
        role: "USER",
        content: content.trim(),
      },
    });

    res.status(201).json({
      success: true,
      message: "Message saved successfully",
      data: message,
    });
  } catch (error) {
    console.error("Create message error:", error);

    res.status(500).json({
      success: false,
      message: "Failed to save message",
    });
  }
};
