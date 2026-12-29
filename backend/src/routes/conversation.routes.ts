import { Router } from "express";

import {
  createConversation,
  getConversation,
} from "../controllers/conversation.controller.js";

import messageRoutes from "./message.routes.js";

const router = Router();

router.post("/", createConversation);
router.get("/:id", getConversation);

router.use("/:id/messages", messageRoutes);

export default router;
