import { Router } from "express";
import {
  createMessage,
  createMessageStream,
  getMessages,
  deleteMessages,
} from "../controllers/message.controller.js";

const router = Router({ mergeParams: true });

router.post("/", createMessage);
router.post("/stream", createMessageStream);
router.get("/", getMessages);
router.delete("/", deleteMessages);

export default router;
