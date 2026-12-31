"use client";

import { useState, useEffect, useRef } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import ChatSidebar from "@/components/assistant/ChatSidebar";
import ChatHeader from "@/components/assistant/ChatHeader";
import { Bot, Send, Sparkles } from "lucide-react";

type ChatMessage = {
  role: "user" | "assistant";
  content: string;
};

const suggestions = [
  "What have you built?",
  "Tell me about your projects",
  "What's your tech stack?",
  "Tell me about your AI work",
  "How can I contact you?",
];

export default function AssistantPage() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [conversationId, setConversationId] = useState<number | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");

  // Reference to the chat's scrollable area
  const chatContainerRef = useRef<HTMLDivElement>(null);

  // Automatically scroll whenever messages or loading state change
  useEffect(() => {
    const container = chatContainerRef.current;

    if (container) {
      container.scrollTo({
        top: container.scrollHeight,
        behavior: "auto",
      });
    }
  }, [messages, isLoading]);

  // Send either typed text or a suggested question directly
  const handleSend = async (text: string = message) => {
    const trimmedMessage = text.trim();

    if (!trimmedMessage || isLoading) return;

    setMessage("");
    setError("");
    setIsLoading(true);

    // Display user message and an empty assistant message
    setMessages((prev) => [
      ...prev,
      { role: "user", content: trimmedMessage },
      { role: "assistant", content: "" },
    ]);

    try {
      const API_URL = process.env.NEXT_PUBLIC_API_URL;

      if (!API_URL) {
        throw new Error("API URL is not configured.");
      }

      let activeConversationId = conversationId;

      // Create conversation if this is the first message
      if (!activeConversationId) {
        const conversationResponse = await fetch(
          `${API_URL}/api/conversations`,
          {
            method: "POST",
            headers: {
              "Content-Type": "application/json",
            },
          }
        );

        if (!conversationResponse.ok) {
          throw new Error("Failed to create conversation.");
        }

        const conversationData = await conversationResponse.json();

        activeConversationId = conversationData.data.id;
        setConversationId(activeConversationId);
      }

      // Connect to Express streaming endpoint
      const response = await fetch(
        `${API_URL}/api/conversations/${activeConversationId}/messages/stream`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Accept: "text/event-stream",
          },
          body: JSON.stringify({
            content: trimmedMessage,
          }),
        }
      );

      if (!response.ok || !response.body) {
        throw new Error("Failed to connect to AI streaming service.");
      }

      const reader = response.body.getReader();
      const decoder = new TextDecoder();

      let buffer = "";

      // Process incoming SSE events
      const processEvent = (event: string) => {
        const dataLines = event
          .split(/\r?\n/)
          .filter((line) => line.startsWith("data:"))
          .map((line) => line.slice(5).trim());

        if (!dataLines.length) return;

        const data = dataLines.join("\n");

        if (data === "[DONE]") return;

        const parsed = JSON.parse(data);

        if (parsed.error) {
          throw new Error(parsed.error);
        }

        if (parsed.token) {
          setMessages((prev) => {
            const updated = [...prev];
            const lastMessage = updated[updated.length - 1];

            if (lastMessage?.role === "assistant") {
              updated[updated.length - 1] = {
                ...lastMessage,
                content: lastMessage.content + parsed.token,
              };
            }

            return updated;
          });
        }
      };

      // Read the stream progressively
      while (true) {
        const { done, value } = await reader.read();

        if (done) break;

        buffer += decoder.decode(value, { stream: true });

        const events = buffer.split(/\r?\n\r?\n/);
        buffer = events.pop() ?? "";

        for (const event of events) {
          processEvent(event);
        }
      }

      // Process any remaining buffered data
      buffer += decoder.decode();

      if (buffer.trim()) {
        processEvent(buffer);
      }

      reader.releaseLock();
    } catch (err) {
      console.error("Chat streaming error:", err);

      setError(
        err instanceof Error
          ? err.message
          : "Something went wrong. Please try again."
      );
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <main className="flex h-dvh overflow-hidden bg-[#F7F8FC] text-slate-900 dark:bg-[#09090B] dark:text-white">
      {/* Sidebar */}
      <ChatSidebar />

      {/* Chat Area */}
      <section className="relative flex min-w-0 flex-1 flex-col overflow-hidden">
        {/* Ambient Background */}
        <div className="pointer-events-none absolute -right-40 -top-40 h-96 w-96 rounded-full bg-purple-400/10 blur-[120px] dark:bg-purple-600/10" />

        <div className="pointer-events-none absolute -bottom-40 left-20 h-96 w-96 rounded-full bg-blue-400/10 blur-[120px] dark:bg-blue-600/10" />

        {/* Header */}
        <ChatHeader />

        {/* Conversation */}
        <div className="relative flex min-h-0 flex-1 flex-col">
          <div
            ref={chatContainerRef}
            className="flex flex-1 flex-col items-center overflow-y-auto px-5 py-10"
          >
            <div className="w-full max-w-3xl">
              {/* Today */}
              <div className="mb-12 text-center">
                <span className="text-[11px] font-semibold tracking-[0.2em] text-slate-400">
                  TODAY
                </span>
              </div>

              {/* Welcome Message */}
              <div className="flex items-start gap-4">
                <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-linear-to-br from-blue-500 to-purple-600 text-white shadow-lg shadow-purple-500/20">
                  <Bot size={19} />
                </div>

                <div className="min-w-0 flex-1">
                  <div className="rounded-2xl rounded-tl-sm border border-slate-200 bg-white p-5 shadow-sm dark:border-white/10 dark:bg-[#111114]">
                    <div className="mb-3 flex items-center gap-2">
                      <Sparkles size={15} className="text-purple-500" />
                      <span className="text-xs font-semibold text-purple-600 dark:text-purple-400">
                        PRANAV&apos;S PORTFOLIO ASSISTANT
                      </span>
                    </div>

                    <h2 className="text-xl font-semibold">
                      Hello! I&apos;m Pranav&apos;s AI assistant. 👋
                    </h2>

                    <p className="mt-3 text-sm leading-7 text-slate-600 dark:text-slate-400">
                      Ask me about his projects, technical skills, education, AI
                      engineering journey, or professional interests.
                    </p>

                    <div className="mt-5 rounded-xl border border-blue-500/20 bg-linear-to-r from-blue-500/5 to-purple-500/10 p-4">
                      <p className="text-xs font-semibold tracking-wider text-blue-600 dark:text-blue-400">
                        PROFESSIONAL PROFILE
                      </p>

                      <p className="mt-2 font-semibold">
                        Web Developer & AI Engineering Enthusiast
                      </p>

                      <p className="mt-1 text-sm text-slate-500 dark:text-slate-400">
                        B.Tech CSE · Data Science & AI
                      </p>
                    </div>
                  </div>
                </div>
              </div>

              {/* Messages */}
              <div className="mt-6 space-y-4">
                {messages.map((msg, index) => {
                  // Hide the empty assistant bubble until the first token arrives
                  if (msg.role === "assistant" && !msg.content) {
                    return null;
                  }

                  return msg.role === "user" ? (
                    <div key={index} className="flex justify-end">
                      <div className="max-w-[80%] rounded-2xl rounded-tr-sm bg-linear-to-r from-blue-500 to-purple-600 px-5 py-3 text-sm leading-6 text-white shadow-lg shadow-blue-500/10">
                        {msg.content}
                      </div>
                    </div>
                  ) : (
                    <div key={index} className="flex items-start gap-4">
                      <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-linear-to-br from-blue-500 to-purple-600 text-white shadow-lg shadow-purple-500/20">
                        <Bot size={19} />
                      </div>
                      <div className="max-w-[80%] rounded-2xl rounded-tl-sm border border-slate-200 bg-white px-5 py-3 text-sm leading-6 text-slate-700 shadow-sm dark:border-white/10 dark:bg-[#111114] dark:text-slate-200">
                        <div className="max-w-none text-sm leading-7">
                          <ReactMarkdown
                            remarkPlugins={[remarkGfm]}
                            components={{
                              h1: ({ children }) => (
                                <h2 className="text-xl font-bold mb-3 mt-4">
                                  {children}
                                </h2>
                              ),
                              h2: ({ children }) => (
                                <h2 className="text-lg font-bold mb-3 mt-4">
                                  {children}
                                </h2>
                              ),
                              h3: ({ children }) => (
                                <h3 className="text-base font-semibold mb-2 mt-4">
                                  {children}
                                </h3>
                              ),
                              p: ({ children }) => (
                                <p className="mb-3">{children}</p>
                              ),
                              ul: ({ children }) => (
                                <ul className="list-disc pl-6 mb-3 space-y-1">
                                  {children}
                                </ul>
                              ),
                              ol: ({ children }) => (
                                <ol className="list-decimal pl-6 mb-3 space-y-1">
                                  {children}
                                </ol>
                              ),
                              strong: ({ children }) => (
                                <strong className="font-bold">{children}</strong>
                              ),
                            }}
                          >
                            {msg.content}
                          </ReactMarkdown>
                        </div>
                      </div>
                    </div>
                  );
                })}

                {isLoading && (
                  <div className="flex items-start gap-4">
                    <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-linear-to-br from-blue-500 to-purple-600 text-white shadow-lg shadow-purple-500/20">
                      <Bot size={19} />
                    </div>
                    <div className="rounded-2xl rounded-tl-sm border border-slate-200 bg-white px-5 py-3 text-sm text-slate-500 shadow-sm dark:border-white/10 dark:bg-[#111114] dark:text-slate-400">
                      Generating response...
                    </div>
                  </div>
                )}

                {error && (
                  <p className="text-center text-xs text-red-500">{error}</p>
                )}
              </div>
            </div>
          </div>

          {/* Bottom Chat Controls */}
          <div className="relative border-t border-slate-200 bg-white/70 px-4 pb-5 pt-4 backdrop-blur-xl dark:border-white/10 dark:bg-[#09090B]/80 sm:px-8">
            <div className="mx-auto max-w-3xl">
              {/* Suggested Questions */}
              <div className="mb-4 flex flex-wrap gap-2">
                {suggestions.map((question) => (
                  <button
                    key={question}
                    type="button"
                    disabled={isLoading}
                    onClick={() => handleSend(question)}
                    className="rounded-full border border-slate-200 bg-white px-4 py-2 text-xs font-medium text-slate-600 transition duration-300 hover:-translate-y-0.5 hover:border-blue-400 hover:text-blue-600 disabled:cursor-not-allowed disabled:opacity-50 dark:border-white/10 dark:bg-[#151518] dark:text-slate-300 dark:hover:border-purple-400 dark:hover:text-purple-300"
                  >
                    {question}
                  </button>
                ))}
              </div>

              {/* Message Input */}
              <div className="flex items-center gap-3 rounded-2xl border border-slate-200 bg-white p-2 shadow-sm transition focus-within:border-blue-400 focus-within:ring-4 focus-within:ring-blue-500/10 dark:border-white/10 dark:bg-[#111114]">
                <input
                  type="text"
                  value={message}
                  onChange={(e) => setMessage(e.target.value)}
                  onKeyDown={(e) => {
                    if (e.key === "Enter") {
                      handleSend();
                    }
                  }}
                  disabled={isLoading}
                  placeholder="Ask me anything about Pranav..."
                  className="min-w-0 flex-1 bg-transparent px-3 py-3 text-sm text-slate-900 outline-none placeholder:text-slate-400 disabled:opacity-50 dark:text-white"
                />

                <button
                  type="button"
                  onClick={() => handleSend()}
                  disabled={!message.trim() || isLoading}
                  aria-label="Send message"
                  className="flex h-11 w-16 items-center justify-center rounded-xl bg-linear-to-r from-blue-500 to-purple-600 text-white transition hover:scale-105 disabled:cursor-not-allowed disabled:opacity-50"
                >
                  <Send size={17} />
                </button>
              </div>

              <p className="mt-3 text-center text-[11px] text-slate-400">
                Powered by Pranav&apos;s Portfolio knowledge
              </p>
            </div>
          </div>
        </div>
      </section>
    </main>
  );
}