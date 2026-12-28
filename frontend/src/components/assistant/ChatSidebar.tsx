import Link from "next/link";

import { ArrowUpRight, Mail, Download } from "lucide-react";
import { Github, Linkedin } from "lucide-brands";

export default function ChatSidebar() {
  return (
    <aside className="hidden h-full w-65 lg:w-67.5 shrink-0 flex-col border-r border-slate-200 bg-white px-7 py-7 dark:border-white/10 dark:bg-[#0D0D0F] md:flex">
      {/* Profile Header */}
      <div className="flex items-center gap-3">
        <Link href="/" className="group block cursor-pointer">
          <div className="flex items-center gap-3">
            {/* Keep your existing PS logo/avatar here */}

            <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-linear-to-br from-blue-500 to-purple-600 text-sm font-bold text-white shadow-lg shadow-purple-500/20">
              PS
            </div>

            <div>
              <h2 className="font-semibold text-foreground transition-colors group-hover:text-primary">
                Pranav Sharma
              </h2>

              <p className="text-sm text-muted">
                Full Stack and AI Engineering
              </p>
            </div>
          </div>
        </Link>
      </div>

      {/* Profile Card */}
      <div className="relative mt-8 flex h-64 flex-col justify-end overflow-hidden rounded-2xl border border-slate-200 bg-linear-to-br from-blue-100 via-purple-100 to-indigo-200 p-4 dark:border-white/10 dark:from-blue-950 dark:via-purple-950 dark:to-slate-900">
        <div className="absolute right-5 top-5 flex h-24 w-24 items-center justify-center rounded-full border border-white/30 bg-white/20 text-4xl font-bold text-blue-700 backdrop-blur-sm dark:text-purple-200">
          PS
        </div>

        <div className="relative z-10">
          <h2 className="text-xl font-bold text-slate-900 dark:text-white">
            Pranav Sharma
          </h2>
          <p className="text-sm text-slate-600 dark:text-slate-300">
            Computer Science · Data Science & AI
          </p>
        </div>
      </div>

      {/* Profile Information */}
      <div className="mt-6 space-y-0 text-sm">
        <div className="flex justify-between gap-3 border-b border-slate-200 py-3 dark:border-white/10">
          <span className="text-slate-500 dark:text-slate-400">Based in</span>
          <span className="font-medium text-slate-900 dark:text-white">
            India
          </span>
        </div>

        <div className="flex justify-between gap-3 border-b border-slate-200 py-3 dark:border-white/10">
          <span className="text-slate-500 dark:text-slate-400">Focus</span>
          <span className="text-right font-medium text-slate-900 dark:text-white">
            Web Development + AI
          </span>
        </div>

        <div className="flex justify-between gap-3 border-b border-slate-200 py-3 dark:border-white/10">
          <span className="text-slate-500 dark:text-slate-400">
            Availability
          </span>
          <span className="text-right font-medium text-slate-900 dark:text-white">
            Open to Opportunities
          </span>
        </div>
      </div>

      {/* Assistant Status */}
      <div className="mt-7 flex items-center gap-2">
        <span className="h-2 w-2 rounded-full bg-sky-500 shadow-[0_0_10px_#38BDF8]" />
        <span className="text-xs text-slate-500 dark:text-slate-400">
          Ask me anything about my work
        </span>
      </div>

      <p className="mt-5 text-xs leading-6 text-slate-500 dark:text-slate-400">
        This assistant answers questions using my portfolio. If it can nott
        answer something, use the contact details below and I will reply
        personally.
      </p>

      {/* Contact Links */}
      <div className="mt-auto border-t border-slate-200 pt-5 dark:border-white/10">
        <div className="flex items-center gap-4">
          <Link
            href="mailto:sharmapranav98766@gmail.com"
            aria-label="Email Pranav"
            className="text-slate-500 transition hover:text-blue-500"
          >
            <Mail size={19} />
          </Link>

          <Link
            href="https://github.com/PranavUI3"
            target="_blank"
            aria-label="GitHub"
            className="text-slate-500 transition hover:text-blue-500"
          >
            <Github size={19} />
          </Link>

          <Link
            href="https://www.linkedin.com/in/pranav-sharma-654886396"
            target="_blank"
            aria-label="LinkedIn"
            className="text-slate-500 transition hover:text-blue-500"
          >
            <Linkedin size={19} />
          </Link>

          <Link
            href="/documents/resume.pdf"
            target="_blank"
            className="ml-auto flex shrink-0 items-center gap-1.5 whitespace-nowrap text-xs font-medium text-blue-600 transition hover:text-purple-500 dark:text-blue-400"
          >
            <Download size={10} />
            Download CV
            <ArrowUpRight size={10} />
          </Link>
        </div>
      </div>
    </aside>
  );
}
