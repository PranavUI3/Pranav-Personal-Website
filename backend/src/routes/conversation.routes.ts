import { Router } from "express";

import {
  createConversation,
  getConversation,
} from "../controllers/conversation.controller.js";

const router = Router();

router.post("/", createConversation);
router.get("/:id", getConversation);

export default router;