import { Bot, Menu, Sparkles } from "lucide-react";
import ThemeToggle from "@/components/ui/ThemeToggle";

interface ChatHeaderProps {
  onOpenSidebar?: () => void;
  isSidebarOpen?: boolean;
}

export default function ChatHeader({
  onOpenSidebar,
  isSidebarOpen = false,
}: ChatHeaderProps) {
  return (
    <header className="flex h-16 shrink-0 items-center justify-between gap-2 border-b border-slate-200 bg-white/80 px-3 backdrop-blur-xl dark:border-white/10 dark:bg-[#09090B]/80 sm:h-20.5 sm:px-8">
      <div className="flex min-w-0 items-center gap-2.5 sm:gap-3">
        {onOpenSidebar ? (
          <button
            type="button"
            onClick={onOpenSidebar}
            aria-label="Open menu"
            aria-expanded={isSidebarOpen}
            className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl border border-slate-200 bg-white text-slate-700 transition hover:border-blue-400 hover:text-blue-600 dark:border-white/10 dark:bg-[#111114] dark:text-slate-200 dark:hover:border-purple-400 dark:hover:text-purple-300 md:hidden"
          >
            <Menu size={20} />
          </button>
        ) : (
          <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-linear-to-br from-blue-500 to-purple-600 text-white md:hidden">
            <Bot size={21} />
          </div>
        )}

        <div className="min-w-0">
          <h1 className="truncate text-base font-semibold text-slate-900 dark:text-white sm:text-lg">
            Ask Pranav
          </h1>

          <p className="hidden truncate text-xs text-slate-500 dark:text-slate-400 sm:block">
            Portfolio assistant · Answers about projects, skills and
            availability
          </p>
        </div>
      </div>

      <div className="flex shrink-0 items-center gap-1.5 rounded-full border border-blue-500/20 bg-blue-500/5 py-1 pl-2.5 pr-1 text-[11px] font-semibold tracking-wider text-blue-600 dark:text-cyan-300 sm:gap-2 sm:px-3 sm:py-1.5 sm:text-xs">
        <Sparkles size={13} className="shrink-0" />
        <span className="whitespace-nowrap sm:hidden">AI</span>
        <span className="hidden whitespace-nowrap sm:inline">
          AI · PROTOTYPE
        </span>
        <ThemeToggle />
      </div>
    </header>
  );
}
