// Input box and the button have a property called `disabled`. Comment them out when you make the final product.

"use client";

import { useState, useEffect, useRef } from "react";
import ChatSidebar from "@/components/assistant/ChatSidebar";
import ChatHeader from "@/components/assistant/ChatHeader";
import { Bot, Send, Sparkles } from "lucide-react";

const suggestions = [
  "What have you built?",
  "Tell me about your projects",
  "What's your tech stack?",
  "Tell me about your AI work",
  "How can I contact you?",
];

export default function AssistantPage() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState<string[]>([]);

  // Reference to the chat's scrollable area
  const chatContainerRef = useRef<HTMLDivElement>(null);

  // Automatically scroll whenever messages change
  useEffect(() => {
    const container = chatContainerRef.current;

    if (container) {
      container.scrollTo({
        top: container.scrollHeight,
        behavior: "auto",
      });
    }
  }, [messages]);

  // Send either typed text or a suggested question directly
  const handleSend = (text: string = message) => {
    const trimmedMessage = text.trim();

    if (!trimmedMessage) return;

    setMessages((prev) => [...prev, trimmedMessage]);
    setMessage("");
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

              {/* User Messages */}
              <div className="mt-6 space-y-4">
                {messages.map((msg, index) => (
                  <div key={index} className="flex justify-end">
                    <div className="max-w-[80%] rounded-2xl rounded-tr-sm bg-linear-to-r from-blue-500 to-purple-600 px-5 py-3 text-sm leading-6 text-white shadow-lg shadow-blue-500/10">
                      {msg}
                    </div>
                  </div>
                ))}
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
                    onClick={() => handleSend(question)}
                    className="rounded-full border border-slate-200 bg-white px-4 py-2 text-xs font-medium text-slate-600 transition duration-300 hover:-translate-y-0.5 hover:border-blue-400 hover:text-blue-600 dark:border-white/10 dark:bg-[#151518] dark:text-slate-300 dark:hover:border-purple-400 dark:hover:text-purple-300"
                  >
                    {question}
                  </button>
                ))}
              </div>

              {/* Message Input - Visual Only for This Step */}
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
                  placeholder="Ask me anything about Pranav..."
                  className="min-w-0 flex-1 bg-transparent px-3 py-3 text-sm text-slate-900 outline-none placeholder:text-slate-400 dark:text-white"
                />

                <button
                  type="button"
                  onClick={() => handleSend()}
                  disabled={!message.trim()}
                  aria-label="Send message"
                  className="flex h-11 w-16 items-center justify-center rounded-xl bg-linear-to-r from-blue-500 to-purple-600 text-white transition hover:scale-105 disabled:cursor-not-allowed disabled:opacity-50"
                >
                  <Send size={17} />
                </button>
              </div>

              <p className="mt-3 text-center text-[11px] text-slate-400">
                Powered by Pranav&apos;s Portfolio knowledge · AI integration
                coming soon
              </p>
            </div>
          </div>
        </div>
      </section>
    </main>
  );
}
