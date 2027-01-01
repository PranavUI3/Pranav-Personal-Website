"use client";

import { useEffect } from "react";
import Link from "next/link";

import { ArrowUpRight, Mail, Download, X } from "lucide-react";
import { Github, Linkedin } from "lucide-brands";

interface ChatSidebarProps {
  isOpen?: boolean;
  onClose?: () => void;
}

interface SidebarContentProps {
  onNavigate?: () => void;
  showCloseButton?: boolean;
  onClose?: () => void;
}

function SidebarContent({
  onNavigate,
  showCloseButton = false,
  onClose,
}: SidebarContentProps) {
  return (
    <>
      {/* Profile Header */}
      <div className="flex items-start justify-between gap-3">
        <Link
          href="/"
          onClick={onNavigate}
          className="group block min-w-0 cursor-pointer"
        >
          <div className="flex items-center gap-3">
            {/* Keep your existing PS logo/avatar here */}

            <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-linear-to-br from-blue-500 to-purple-600 text-sm font-bold text-white shadow-lg shadow-purple-500/20">
              PS
            </div>

            <div className="min-w-0">
              <h2 className="truncate font-semibold text-foreground transition-colors group-hover:text-primary">
                Pranav Sharma
              </h2>

              <p className="text-sm text-muted">
                Full Stack and AI Engineering
              </p>
            </div>
          </div>
        </Link>

        {showCloseButton && onClose && (
          <button
            type="button"
            onClick={onClose}
            aria-label="Close sidebar"
            className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl border border-slate-200 text-slate-600 transition hover:border-blue-400 hover:text-blue-600 dark:border-white/10 dark:text-slate-300 dark:hover:border-purple-400 dark:hover:text-purple-300"
          >
            <X size={19} />
          </button>
        )}
      </div>

      {/* Profile Card */}
      <div className="relative mt-8 flex h-64 shrink-0 flex-col justify-end overflow-hidden rounded-2xl border border-slate-200 bg-linear-to-br from-blue-100 via-purple-100 to-indigo-200 p-4 dark:border-white/10 dark:from-blue-950 dark:via-purple-950 dark:to-slate-900">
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
        <span className="h-2 w-2 shrink-0 rounded-full bg-sky-500 shadow-[0_0_10px_#38BDF8]" />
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
            onClick={onNavigate}
            aria-label="Email Pranav"
            className="text-slate-500 transition hover:text-blue-500"
          >
            <Mail size={19} />
          </Link>

          <Link
            href="https://github.com/PranavUI3"
            target="_blank"
            rel="noopener noreferrer"
            onClick={onNavigate}
            aria-label="GitHub"
            className="text-slate-500 transition hover:text-blue-500"
          >
            <Github size={19} />
          </Link>

          <Link
            href="https://www.linkedin.com/in/pranav-sharma-654886396"
            target="_blank"
            rel="noopener noreferrer"
            onClick={onNavigate}
            aria-label="LinkedIn"
            className="text-slate-500 transition hover:text-blue-500"
          >
            <Linkedin size={19} />
          </Link>

          <Link
            href="/documents/resume.pdf"
            target="_blank"
            rel="noopener noreferrer"
            onClick={onNavigate}
            className="ml-auto flex shrink-0 items-center gap-1.5 whitespace-nowrap text-xs font-medium text-blue-600 transition hover:text-purple-500 dark:text-blue-400"
          >
            <Download size={10} />
            Download CV
            <ArrowUpRight size={10} />
          </Link>
        </div>
      </div>
    </>
  );
}

export default function ChatSidebar({
  isOpen = false,
  onClose,
}: ChatSidebarProps) {
  useEffect(() => {
    if (!isOpen) return;

    const previousOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";

    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") {
        onClose?.();
      }
    };

    const mediaQuery = window.matchMedia("(min-width: 768px)");
    const handleMediaChange = (event: MediaQueryListEvent) => {
      if (event.matches) {
        onClose?.();
      }
    };

    window.addEventListener("keydown", handleKeyDown);
    mediaQuery.addEventListener("change", handleMediaChange);

    return () => {
      document.body.style.overflow = previousOverflow;
      window.removeEventListener("keydown", handleKeyDown);
      mediaQuery.removeEventListener("change", handleMediaChange);
    };
  }, [isOpen, onClose]);

  return (
    <>
      {/* Desktop Sidebar (preserved layout) */}
      <aside className="hidden h-full w-65 shrink-0 flex-col border-r border-slate-200 bg-white px-7 py-7 dark:border-white/10 dark:bg-[#0D0D0F] md:flex lg:w-67.5">
        <SidebarContent />
      </aside>

      {/* Mobile Drawer Backdrop */}
      {isOpen && (
        <div
          aria-hidden="true"
          onClick={onClose}
          className="fixed inset-0 z-40 bg-black/50 backdrop-blur-[2px] md:hidden"
        />
      )}

      {/* Mobile Slide-In Drawer */}
      <aside
        role="dialog"
        aria-modal={isOpen ? "true" : undefined}
        aria-label="Portfolio profile sidebar"
        aria-hidden={!isOpen}
        className={`fixed inset-y-0 left-0 z-50 flex h-dvh w-[min(85vw,19rem)] flex-col overflow-y-auto overscroll-contain border-r border-slate-200 bg-white px-6 py-6 shadow-2xl transition-[transform,visibility] duration-300 ease-out dark:border-white/10 dark:bg-[#0D0D0F] md:hidden ${
          isOpen
            ? "visible translate-x-0"
            : "invisible -translate-x-full pointer-events-none"
        }`}
      >
        <SidebarContent
          showCloseButton
          onClose={onClose}
          onNavigate={onClose}
        />
      </aside>
    </>
  );
}
