import { Router } from "express";
import { createMessage } from "../controllers/message.controller.js";

const router = Router({ mergeParams: true });

router.post("/", createMessage);

export default router;