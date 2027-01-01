"use client";

import { useState, useEffect, useRef, useCallback } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import ChatSidebar from "@/components/assistant/ChatSidebar";
import ChatHeader from "@/components/assistant/ChatHeader";
import { Bot, ArrowUp, Sparkles } from "lucide-react";

const ACTIVE_CONVERSATION_STORAGE_KEY = "pranav_ai_active_conversation_id";

type ChatMessage = {
  id?: number;
  clientKey: string;
  role: "user" | "assistant";
  content: string;
};

type BackendMessage = {
  id: number;
  role: "USER" | "ASSISTANT";
  content: string;
  createdAt?: string;
};

const suggestions = [
  "What have you built?",
  "Tell me about your projects",
  "What's your tech stack?",
  "Tell me about your AI work",
  "How can I contact you?",
];

function parsePositiveIntegerId(value: unknown): number | null {
  if (typeof value === "number") {
    return Number.isSafeInteger(value) && value > 0 ? value : null;
  }

  if (typeof value === "string" && /^\d+$/.test(value.trim())) {
    const parsed = Number(value.trim());
    return Number.isSafeInteger(parsed) && parsed > 0 ? parsed : null;
  }

  return null;
}

function readSavedConversationId(): number | null {
  try {
    const raw = window.localStorage.getItem(ACTIVE_CONVERSATION_STORAGE_KEY);
    if (!raw) return null;

    const parsed = parsePositiveIntegerId(raw);
    if (parsed === null) {
      window.localStorage.removeItem(ACTIVE_CONVERSATION_STORAGE_KEY);
      return null;
    }

    return parsed;
  } catch {
    return null;
  }
}

function saveConversationId(id: number): void {
  try {
    window.localStorage.setItem(ACTIVE_CONVERSATION_STORAGE_KEY, String(id));
  } catch {
    // Ignore storage failures (e.g., restricted browsing mode)
  }
}

function clearSavedConversationId(): void {
  try {
    window.localStorage.removeItem(ACTIVE_CONVERSATION_STORAGE_KEY);
  } catch {
    // Ignore storage failures
  }
}

function normalizeRestoredMessages(rawMessages: unknown): ChatMessage[] {
  if (!Array.isArray(rawMessages)) return [];

  const sorted = [...rawMessages]
    .filter((item): item is BackendMessage => {
      if (!item || typeof item !== "object") return false;
      const candidate = item as Partial<BackendMessage>;
      return (
        (candidate.role === "USER" || candidate.role === "ASSISTANT") &&
        typeof candidate.content === "string"
      );
    })
    .sort((a, b) => {
      const timeA = a.createdAt ? Date.parse(a.createdAt) : 0;
      const timeB = b.createdAt ? Date.parse(b.createdAt) : 0;

      if (Number.isFinite(timeA) && Number.isFinite(timeB) && timeA !== timeB) {
        return timeA - timeB;
      }

      return (a.id ?? 0) - (b.id ?? 0);
    });

  const seenIds = new Set<number>();
  const normalized: ChatMessage[] = [];

  for (const msg of sorted) {
    if (typeof msg.id === "number") {
      if (seenIds.has(msg.id)) continue;
      seenIds.add(msg.id);
    }

    normalized.push({
      id: typeof msg.id === "number" ? msg.id : undefined,
      clientKey:
        typeof msg.id === "number"
          ? `restored-${msg.id}`
          : `restored-idx-${normalized.length}`,
      role: msg.role === "USER" ? "user" : "assistant",
      content: msg.content,
    });
  }

  return normalized;
}

export default function AssistantPage() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [conversationId, setConversationId] = useState<number | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [isRestoring, setIsRestoring] = useState(false);
  const [error, setError] = useState("");
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);

  // Reference to the chat's scrollable area and composer textarea
  const chatContainerRef = useRef<HTMLDivElement>(null);
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  // Refs for unmount and race-condition safety
  const isMountedRef = useRef(true);
  const hasStartedSendingRef = useRef(false);
  const isSendingRef = useRef(false);
  const isRestoringRef = useRef(false);
  const localMessageSeqRef = useRef(0);
  const conversationIdRef = useRef<number | null>(null);
  const creatingConversationPromiseRef = useRef<Promise<number> | null>(null);
  const restoreAbortRef = useRef<AbortController | null>(null);

  const openSidebar = useCallback(() => setIsSidebarOpen(true), []);
  const closeSidebar = useCallback(() => setIsSidebarOpen(false), []);

  useEffect(() => {
    conversationIdRef.current = conversationId;
  }, [conversationId]);

  useEffect(() => {
    isMountedRef.current = true;
    const API_URL = process.env.NEXT_PUBLIC_API_URL;
    const savedId = readSavedConversationId();

    if (!savedId || !API_URL) {
      return () => {
        isMountedRef.current = false;
      };
    }

    const controller = new AbortController();
    restoreAbortRef.current = controller;
    isRestoringRef.current = true;

    const restoreConversation = async () => {
      try {
        await Promise.resolve();
        if (
          controller.signal.aborted ||
          !isMountedRef.current ||
          hasStartedSendingRef.current
        ) {
          return;
        }

        setIsRestoring(true);

        const response = await fetch(`${API_URL}/api/conversations/${savedId}`, {
          method: "GET",
          signal: controller.signal,
        });

        if (
          controller.signal.aborted ||
          !isMountedRef.current ||
          hasStartedSendingRef.current
        ) {
          return;
        }

        if (response.status === 400 || response.status === 404) {
          clearSavedConversationId();
          conversationIdRef.current = null;
          setConversationId(null);
          return;
        }

        if (!response.ok) {
          throw new Error("Failed to restore previous conversation.");
        }

        const payload = await response.json();

        if (
          controller.signal.aborted ||
          !isMountedRef.current ||
          hasStartedSendingRef.current
        ) {
          return;
        }

        const restoredId = parsePositiveIntegerId(payload?.data?.id);
        if (!restoredId) {
          clearSavedConversationId();
          conversationIdRef.current = null;
          setConversationId(null);
          return;
        }

        const restoredMessages = normalizeRestoredMessages(
          payload?.data?.messages
        );

        saveConversationId(restoredId);
        conversationIdRef.current = restoredId;
        setConversationId(restoredId);
        setMessages(restoredMessages);
      } catch (err) {
        if (controller.signal.aborted || !isMountedRef.current) {
          return;
        }

        console.error("Restore conversation error:", err);
        setError("Could not restore your previous conversation.");
      } finally {
        if (restoreAbortRef.current === controller) {
          restoreAbortRef.current = null;
        }
        isRestoringRef.current = false;

        if (isMountedRef.current && !hasStartedSendingRef.current) {
          setIsRestoring(false);
        }
      }
    };

    void restoreConversation();

    return () => {
      isMountedRef.current = false;
      isRestoringRef.current = false;
      controller.abort();
    };
  }, []);

  // Auto-resize composer textarea cleanly up to ~5 lines
  useEffect(() => {
    const el = textareaRef.current;
    if (!el) return;
    el.style.height = "auto";
    el.style.height = `${Math.min(el.scrollHeight, 128)}px`;
  }, [message]);

  // Automatically scroll the chat message container when messages or loading state change
  useEffect(() => {
    const container = chatContainerRef.current;

    if (container) {
      container.scrollTo({
        top: container.scrollHeight,
        behavior: "auto",
      });
    }
  }, [messages, isLoading]);

  const ensureConversationId = async (apiUrl: string): Promise<number> => {
    const existingId = conversationIdRef.current;
    if (existingId) {
      return existingId;
    }

    if (creatingConversationPromiseRef.current) {
      return creatingConversationPromiseRef.current;
    }

    const createPromise = (async () => {
      const conversationResponse = await fetch(`${apiUrl}/api/conversations`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
      });

      if (!conversationResponse.ok) {
        throw new Error("Failed to create conversation.");
      }

      const conversationData = await conversationResponse.json();
      const newConversationId = parsePositiveIntegerId(
        conversationData?.data?.id
      );

      if (!newConversationId) {
        throw new Error("Received an invalid conversation ID.");
      }

      saveConversationId(newConversationId);
      conversationIdRef.current = newConversationId;

      if (isMountedRef.current) {
        setConversationId(newConversationId);
      }

      return newConversationId;
    })();

    creatingConversationPromiseRef.current = createPromise;

    try {
      return await createPromise;
    } finally {
      if (creatingConversationPromiseRef.current === createPromise) {
        creatingConversationPromiseRef.current = null;
      }
    }
  };

  // Send either typed text or a suggested question directly
  const handleSend = async (text: string = message) => {
    const trimmedMessage = text.trim();

    if (
      !trimmedMessage ||
      isSendingRef.current ||
      isRestoringRef.current ||
      isLoading
    ) {
      return;
    }

    // Prevent an in-flight initial history fetch from overwriting new messages
    hasStartedSendingRef.current = true;
    restoreAbortRef.current?.abort();
    restoreAbortRef.current = null;
    isSendingRef.current = true;

    const userKey = `local-user-${++localMessageSeqRef.current}`;
    const assistantKey = `local-assistant-${++localMessageSeqRef.current}`;

    setMessage("");
    setError("");
    setIsRestoring(false);
    setIsLoading(true);

    // Display user message and an empty assistant placeholder
    setMessages((prev) => [
      ...prev,
      { clientKey: userKey, role: "user", content: trimmedMessage },
      { clientKey: assistantKey, role: "assistant", content: "" },
    ]);

    try {
      const API_URL = process.env.NEXT_PUBLIC_API_URL;

      if (!API_URL) {
        throw new Error("API URL is not configured.");
      }

      const activeConversationId = await ensureConversationId(API_URL);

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

      if (response.status === 404) {
        clearSavedConversationId();
        conversationIdRef.current = null;
        if (isMountedRef.current) {
          setConversationId(null);
        }
        throw new Error(
          "Your previous conversation could not be found. Please send your message again to start a new chat."
        );
      }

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

        if (parsed.token && isMountedRef.current) {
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

        if (parsed.done && parsed.messageId && isMountedRef.current) {
          const savedMessageId = parsePositiveIntegerId(parsed.messageId);
          if (savedMessageId) {
            setMessages((prev) => {
              const updated = [...prev];
              const lastMessage = updated[updated.length - 1];

              if (lastMessage?.role === "assistant") {
                updated[updated.length - 1] = {
                  ...lastMessage,
                  id: savedMessageId,
                };
              }

              return updated;
            });
          }
        }
      };

      try {
        // Read the stream progressively
        while (true) {
          if (!isMountedRef.current) break;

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

        if (buffer.trim() && isMountedRef.current) {
          processEvent(buffer);
        }
      } finally {
        reader.releaseLock();
      }
    } catch (err) {
      console.error("Chat streaming error:", err);

      if (isMountedRef.current) {
        setError(
          err instanceof Error
            ? err.message
            : "Something went wrong. Please try again."
        );
      }
    } finally {
      isSendingRef.current = false;
      if (isMountedRef.current) {
        setIsLoading(false);
      }
    }
  };

  return (
    <main className="flex h-dvh w-full overflow-hidden overflow-x-hidden bg-[#F7F8FC] text-slate-900 dark:bg-[#09090B] dark:text-white">
      {/* Sidebar (desktop fixed, mobile slide-in drawer) */}
      <ChatSidebar isOpen={isSidebarOpen} onClose={closeSidebar} />

      {/* Chat Area */}
      <section className="relative flex min-h-0 min-w-0 flex-1 flex-col overflow-hidden">
        {/* Ambient Background */}
        <div className="pointer-events-none absolute -right-40 -top-40 h-96 w-96 rounded-full bg-purple-400/10 blur-[120px] dark:bg-purple-600/10" />

        <div className="pointer-events-none absolute -bottom-40 left-20 h-96 w-96 rounded-full bg-blue-400/10 blur-[120px] dark:bg-blue-600/10" />

        {/* Header */}
        <ChatHeader
          onOpenSidebar={openSidebar}
          isSidebarOpen={isSidebarOpen}
        />

        {/* Conversation */}
        <div className="relative flex min-h-0 flex-1 flex-col overflow-hidden">
          <div
            ref={chatContainerRef}
            className="min-h-0 flex-1 overflow-y-auto overflow-x-hidden overscroll-y-contain px-3 py-5 sm:px-5 sm:py-10"
          >
            <div className="mx-auto w-full max-w-3xl">
              {/* Today */}
              <div className="mb-6 text-center sm:mb-12">
                <span className="text-[11px] font-semibold tracking-[0.2em] text-slate-400">
                  TODAY
                </span>
              </div>

              {/* Welcome Message */}
              <div className="flex items-start gap-2.5 sm:gap-4">
                <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-xl bg-linear-to-br from-blue-500 to-purple-600 text-white shadow-lg shadow-purple-500/20 sm:h-9 sm:w-9">
                  <Bot size={17} className="sm:h-[19px] sm:w-[19px]" />
                </div>

                <div className="min-w-0 flex-1">
                  <div className="rounded-2xl rounded-tl-sm border border-slate-200 bg-white p-4 shadow-sm dark:border-white/10 dark:bg-[#111114] sm:p-5">
                    <div className="mb-2.5 flex items-center gap-2 sm:mb-3">
                      <Sparkles size={15} className="shrink-0 text-purple-500" />
                      <span className="text-[11px] font-semibold text-purple-600 dark:text-purple-400 sm:text-xs">
                        PRANAV&apos;S PORTFOLIO ASSISTANT
                      </span>
                    </div>

                    <h2 className="text-lg font-semibold sm:text-xl">
                      Hello! I&apos;m Pranav&apos;s AI assistant. 👋
                    </h2>

                    <p className="mt-2.5 text-sm leading-6 text-slate-600 dark:text-slate-400 sm:mt-3 sm:leading-7">
                      Ask me about his projects, technical skills, education, AI
                      engineering journey, or professional interests.
                    </p>

                    <div className="mt-4 rounded-xl border border-blue-500/20 bg-linear-to-r from-blue-500/5 to-purple-500/10 p-3.5 sm:mt-5 sm:p-4">
                      <p className="text-[11px] font-semibold tracking-wider text-blue-600 dark:text-blue-400 sm:text-xs">
                        PROFESSIONAL PROFILE
                      </p>

                      <p className="mt-1.5 text-sm font-semibold sm:mt-2 sm:text-base">
                        Web Developer & AI Engineering Enthusiast
                      </p>

                      <p className="mt-1 text-xs text-slate-500 dark:text-slate-400 sm:text-sm">
                        B.Tech CSE · Data Science & AI
                      </p>
                    </div>
                  </div>
                </div>
              </div>

              {isRestoring && (
                <p className="mt-4 text-center text-xs text-slate-400">
                  Restoring previous conversation...
                </p>
              )}

              {/* Messages */}
              <div className="mt-5 space-y-3.5 sm:mt-6 sm:space-y-4">
                {messages.map((msg) => {
                  // Hide the empty assistant bubble until the first token arrives
                  if (msg.role === "assistant" && !msg.content) {
                    return null;
                  }

                  const messageKey = msg.clientKey;

                  return msg.role === "user" ? (
                    <div key={messageKey} className="flex justify-end">
                      <div className="max-w-[88%] break-words rounded-2xl rounded-tr-sm bg-linear-to-r from-blue-500 to-purple-600 px-4 py-2.5 text-sm leading-6 text-white shadow-lg shadow-blue-500/10 sm:max-w-[80%] sm:px-5 sm:py-3">
                        {msg.content}
                      </div>
                    </div>
                  ) : (
                    <div
                      key={messageKey}
                      className="flex items-start gap-2.5 sm:gap-4"
                    >
                      <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-xl bg-linear-to-br from-blue-500 to-purple-600 text-white shadow-lg shadow-purple-500/20 sm:h-9 sm:w-9">
                        <Bot size={17} className="sm:h-[19px] sm:w-[19px]" />
                      </div>
                      <div className="min-w-0 max-w-[88%] break-words rounded-2xl rounded-tl-sm border border-slate-200 bg-white px-4 py-2.5 text-sm leading-6 text-slate-700 shadow-sm dark:border-white/10 dark:bg-[#111114] dark:text-slate-200 sm:max-w-[80%] sm:px-5 sm:py-3">
                        <div className="max-w-none text-sm leading-6 sm:leading-7">
                          <ReactMarkdown
                            remarkPlugins={[remarkGfm]}
                            components={{
                              h1: ({ children }) => (
                                <h2 className="mb-2.5 mt-3.5 text-lg font-bold sm:mb-3 sm:mt-4 sm:text-xl">
                                  {children}
                                </h2>
                              ),
                              h2: ({ children }) => (
                                <h2 className="mb-2.5 mt-3.5 text-base font-bold sm:mb-3 sm:mt-4 sm:text-lg">
                                  {children}
                                </h2>
                              ),
                              h3: ({ children }) => (
                                <h3 className="mb-2 mt-3.5 text-sm font-semibold sm:mt-4 sm:text-base">
                                  {children}
                                </h3>
                              ),
                              p: ({ children }) => (
                                <p className="mb-2.5 last:mb-0 sm:mb-3">
                                  {children}
                                </p>
                              ),
                              ul: ({ children }) => (
                                <ul className="mb-2.5 list-disc space-y-1 pl-5 sm:mb-3 sm:pl-6">
                                  {children}
                                </ul>
                              ),
                              ol: ({ children }) => (
                                <ol className="mb-2.5 list-decimal space-y-1 pl-5 sm:mb-3 sm:pl-6">
                                  {children}
                                </ol>
                              ),
                              a: ({ href, children }) => (
                                <a
                                  href={href}
                                  target="_blank"
                                  rel="noopener noreferrer"
                                  className="break-all font-medium text-blue-600 underline decoration-blue-500/40 underline-offset-2 hover:text-blue-700 dark:text-blue-400 dark:hover:text-blue-300"
                                >
                                  {children}
                                </a>
                              ),
                              pre: ({ children }) => (
                                <pre className="my-2.5 overflow-x-auto rounded-lg bg-slate-100 p-3 text-xs dark:bg-white/5">
                                  {children}
                                </pre>
                              ),
                              code: ({ children }) => (
                                <code className="break-words rounded bg-slate-100 px-1 py-0.5 text-[0.85em] dark:bg-white/10">
                                  {children}
                                </code>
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
                  <div className="flex items-start gap-2.5 sm:gap-4">
                    <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-xl bg-linear-to-br from-blue-500 to-purple-600 text-white shadow-lg shadow-purple-500/20 sm:h-9 sm:w-9">
                      <Bot size={17} className="sm:h-[19px] sm:w-[19px]" />
                    </div>
                    <div className="rounded-2xl rounded-tl-sm border border-slate-200 bg-white px-4 py-2.5 text-sm text-slate-500 shadow-sm dark:border-white/10 dark:bg-[#111114] dark:text-slate-400 sm:px-5 sm:py-3">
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
          <div className="relative shrink-0 bg-linear-to-t from-[#F7F8FC] via-[#F7F8FC]/95 to-transparent px-3 pb-[max(0.625rem,env(safe-area-inset-bottom))] pt-2 dark:from-[#09090B] dark:via-[#09090B]/95 dark:to-transparent sm:px-6 sm:pb-4 sm:pt-3">
            <div className="mx-auto w-full max-w-3xl">
              {/* Suggested Questions (compact horizontal scroll row on mobile & desktop) */}
              <div className="mb-2 flex flex-nowrap gap-1.5 overflow-x-auto pb-0.5 [-ms-overflow-style:none] [scrollbar-width:none] [&::-webkit-scrollbar]:hidden sm:mb-2.5 sm:flex-wrap sm:justify-center sm:gap-2">
                {suggestions.map((question) => (
                  <button
                    key={question}
                    type="button"
                    disabled={isLoading || isRestoring}
                    onClick={() => handleSend(question)}
                    className="shrink-0 whitespace-nowrap rounded-full border border-slate-200/90 bg-white/90 px-3 py-1.5 text-[11px] font-medium text-slate-600 shadow-xs transition hover:border-blue-400/70 hover:text-blue-600 disabled:cursor-not-allowed disabled:opacity-50 dark:border-white/10 dark:bg-[#151518]/90 dark:text-slate-300 dark:hover:border-purple-400/60 dark:hover:text-purple-300 sm:px-3.5 sm:py-1.5 sm:text-xs"
                  >
                    {question}
                  </button>
                ))}
              </div>

              {/* Message Composer */}
              <form
                onSubmit={(e) => {
                  e.preventDefault();
                  void handleSend();
                }}
                onClick={(e) => {
                  if (
                    e.target === e.currentTarget &&
                    textareaRef.current &&
                    !isLoading
                  ) {
                    textareaRef.current.focus();
                  }
                }}
                className="flex items-end gap-2 rounded-[22px] border border-slate-200/90 bg-white px-3.5 py-2 shadow-[0_6px_24px_rgba(15,23,42,0.06)] transition focus-within:border-blue-400/80 focus-within:ring-2 focus-within:ring-blue-500/15 dark:border-white/12 dark:bg-[#141418] dark:shadow-[0_8px_28px_rgba(0,0,0,0.45)] dark:focus-within:border-purple-400/60 dark:focus-within:ring-purple-500/15 sm:px-4 sm:py-2.5"
              >
                <textarea
                  ref={textareaRef}
                  rows={1}
                  value={message}
                  onChange={(e) => setMessage(e.target.value)}
                  onKeyDown={(e) => {
                    if (e.key === "Enter" && !e.shiftKey) {
                      e.preventDefault();
                      void handleSend();
                    }
                  }}
                  disabled={isLoading}
                  placeholder="Ask me anything about Pranav..."
                  aria-label="Message input"
                  className="max-h-32 min-h-[24px] min-w-0 flex-1 resize-none overflow-y-auto bg-transparent py-1 text-base leading-6 text-slate-900 outline-none placeholder:text-slate-400 disabled:opacity-50 dark:text-white sm:py-1.5 sm:text-sm"
                />

                <button
                  type="submit"
                  disabled={!message.trim() || isLoading || isRestoring}
                  aria-label="Send message"
                  className="flex h-9 w-9 shrink-0 items-center justify-center rounded-full bg-linear-to-r from-blue-500 to-purple-600 text-white shadow-sm shadow-purple-500/20 transition hover:brightness-110 active:scale-95 disabled:cursor-not-allowed disabled:opacity-40 disabled:shadow-none sm:h-9.5 sm:w-9.5"
                >
                  <ArrowUp size={18} strokeWidth={2.25} />
                </button>
              </form>

              <p className="mt-1.5 text-center text-[10px] text-slate-400/90 sm:text-[11px]">
                Powered by Pranav&apos;s Portfolio knowledge
              </p>
            </div>
          </div>
        </div>
      </section>
    </main>
  );
}
