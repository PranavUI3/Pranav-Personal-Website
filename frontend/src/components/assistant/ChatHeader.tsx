import { Bot, Sparkles } from "lucide-react";
import ThemeToggle from "@/components/ui/ThemeToggle";

export default function ChatHeader() {
  return (
    <header className="flex h-20.5 shrink-0 items-center justify-between border-b border-slate-200 bg-white/80 px-5 backdrop-blur-xl dark:border-white/10 dark:bg-[#09090B]/80 sm:px-8">
      <div className="flex items-center gap-3">
        <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-linear-to-br from-blue-500 to-purple-600 text-white md:hidden">
          <Bot size={21} />
        </div>

        <div>
          <h1 className="text-lg font-semibold text-slate-900 dark:text-white">
            Ask Pranav
          </h1>

          <p className="hidden text-xs text-slate-500 dark:text-slate-400 sm:block">
            Portfolio assistant · Answers about projects, skills and
            availability
          </p>
        </div>
      </div>

      <div className="flex items-center gap-2 rounded-full border border-blue-500/20 bg-blue-500/5 px-3 py-1.5 text-xs font-semibold tracking-wider text-blue-600 dark:text-cyan-300">
        <Sparkles size={13} />
        AI · PROTOTYPE
        <ThemeToggle />
      </div>
    </header>
  );
}
