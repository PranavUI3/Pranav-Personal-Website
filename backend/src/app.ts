import express from "express";
import cors from "cors";
import helmet from "helmet";

import conversationRoutes from "./routes/conversation.routes.js";

const app = express();

// Security middleware
app.use(helmet());

// Allow requests from Next.js frontend
const allowedOrigins = [
  "http://localhost:3000",
  "https://pranav-portfolio-website-ten.vercel.app",
];

app.use(cors({
  origin: allowedOrigins,
  methods: ["GET", "POST", "DELETE"],
  credentials: true,
}));

// Parse incoming JSON
app.use(express.json());

// Register API routes
app.use("/api/conversations", conversationRoutes);

// Health check endpoint
app.get("/api/health", (_req, res) => {
  res.status(200).json({
    success: true,
    message: "Portfolio backend is running!",
    timestamp: new Date().toISOString(),
  });
});

export default app;
