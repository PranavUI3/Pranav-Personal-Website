import { Router } from "express";
import {
  createMessage,
  getMessages,
  deleteMessages,
} from "../controllers/message.controller.js";

const router = Router({ mergeParams: true });

router.post("/", createMessage);
router.get("/", getMessages);
router.delete("/", deleteMessages);

export default router;
