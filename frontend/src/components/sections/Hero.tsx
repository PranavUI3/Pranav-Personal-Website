import Link from "next/link";
import { ArrowDown, ArrowUpRight, Download, Sparkles } from "lucide-react";

import Container from "@/components/ui/Container";

export default function Hero() {
  return (
    <section
      id="home"
      className="relative flex min-h-[calc(100vh-80px)] items-center overflow-hidden py-20 md:py-24"
    >
      {/* Background decoration */}
      <div className="pointer-events-none absolute -left-40 top-20 h-80 w-80 rounded-full bg-primary/10 blur-[100px]" />

      <div className="pointer-events-none absolute -right-40 bottom-10 h-96 w-96 rounded-full bg-secondary/10 blur-[120px]" />

      <Container>
        <div className="relative grid items-center gap-14 lg:grid-cols-2 lg:gap-20">
          {/* LEFT: Introduction */}
          <div className="animate-fade-up">
            {/* Availability badge */}
            <div className="mb-7 inline-flex items-center gap-2 rounded-full border border-border bg-surface/80 px-4 py-2">
              <span className="relative flex h-2.5 w-2.5">
                <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-green-500 opacity-50" />
                <span className="relative inline-flex h-2.5 w-2.5 rounded-full bg-green-500" />
              </span>

              <span className="text-xs font-medium text-muted sm:text-sm">
                Exploring opportunities & building projects
              </span>
            </div>

            {/* Main heading */}
            <p className="mb-3 text-lg font-medium text-muted">Hello, I am</p>

            <h1 className="text-4xl font-extrabold leading-tight tracking-tight sm:text-5xl xl:text-6xl">
              Pranav
              <br />
              <span className="gradient-text animate-gradient">Sharma.</span>
            </h1>

            {/* Professional title */}
            <h2 className="mt-6 text-xl font-bold leading-snug text-foreground sm:text-2xl">
              Web Developer <span className="gradient-text">|</span>{" "}
              <span className="gradient-text">AI Engineering Enthusiast</span>
            </h2>

            {/* Description */}
            <p className="mt-6 max-w-xl text-base leading-8 text-muted sm:text-lg">
              I enjoy building modern web applications and exploring the world
              of Artificial Intelligence. Currently, I am focused on full-stack
              development, AI engineering and creating projects that solve
              real-world problems.
            </p>

            {/* Action buttons */}
            <div className="mt-9 flex flex-wrap items-center gap-4">
              <Link
                href="/projects"
                className="group inline-flex items-center gap-2 rounded-xl gradient-button px-6 py-3.5 text-sm font-semibold shadow-lg shadow-primary/20"
              >
                Explore Projects
                <ArrowUpRight
                  size={18}
                  className="transition-transform group-hover:translate-x-1 group-hover:-translate-y-1"
                />
              </Link>

              <a
                href="/documents/resume.pdf"
                download
                className="inline-flex items-center gap-2 rounded-xl border border-border bg-surface px-6 py-3.5 text-sm font-semibold text-foreground transition-all duration-300 hover:border-primary hover:text-primary"
              >
                Download CV
                <Download size={17} />
              </a>
            </div>

            {/* Social links */}
            <div className="mt-10 flex items-center gap-5">
              <span className="text-sm text-muted">Find me on</span>

              <a
                href="https://github.com/PranavUI3"
                target="_blank"
                rel="noopener noreferrer"
                aria-label="GitHub profile"
                className="text-muted transition-colors hover:text-primary"
              >
                <svg
                  viewBox="0 0 24 24"
                  width="22"
                  height="22"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth="2"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  aria-hidden="true"
                >
                  <path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4" />
                  <path d="M9 18c-4.51 2-5-2-7-2" />
                </svg>
              </a>

              <a
                href="https://www.linkedin.com/in/your-profile/"
                target="_blank"
                rel="noopener noreferrer"
                aria-label="LinkedIn profile"
                className="text-muted transition-colors hover:text-primary"
              >
                <svg
                  viewBox="0 0 24 24"
                  width="22"
                  height="22"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth="2"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  aria-hidden="true"
                >
                  <path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z" />
                  <rect width="4" height="12" x="2" y="9" />
                  <circle cx="4" cy="4" r="2" />
                </svg>
              </a>
            </div>
          </div>

          {/* RIGHT: Profile photograph placeholder */}
          <div className="relative mx-auto w-full max-w-md animate-fade-up lg:max-w-none">
            {/* Gradient glow */}
            <div className="absolute inset-5 rounded-full bg-gradient-to-br from-primary/30 via-secondary/20 to-transparent blur-3xl" />

            {/* Decorative ring */}
            <div className="animate-float relative mx-auto aspect-square w-full max-w-105 rounded-4xl border border-primary/30 bg-gradient-to-br from-primary/10 via-surface to-secondary/10 p-3">
              <div className="relative flex h-full w-full flex-col items-center justify-center overflow-hidden rounded-3xl border border-border bg-surface-secondary">
                {/* Decorative gradient */}
                <div className="absolute inset-0 bg-gradient-to-br from-primary/10 via-transparent to-secondary/15" />

                <div className="relative z-10 flex flex-col items-center gap-4 text-center">
                  <div className="flex h-24 w-24 items-center justify-center rounded-full gradient-bg shadow-xl shadow-primary/20">
                    <span className="text-5xl font-bold text-white">P</span>
                  </div>

                  <div>
                    <p className="text-xl font-bold text-foreground">
                      Your Photo Here
                    </p>

                    <p className="mt-2 text-sm text-muted">
                      Profile photograph coming soon
                    </p>
                  </div>

                  <div className="flex items-center gap-2 rounded-full border border-border bg-surface px-4 py-2">
                    <Sparkles size={15} className="text-primary" />

                    <span className="text-xs font-medium text-muted">
                      Developer · AI Enthusiast
                    </span>
                  </div>
                </div>
              </div>
            </div>

            {/* Floating decoration */}
            <div className="absolute -right-4 top-12 rounded-xl border border-border glass p-3 shadow-xl sm:-right-8">
              <Sparkles size={22} className="text-primary" />
            </div>

            <div className="absolute -bottom-5 -left-3 rounded-xl border border-border glass px-4 py-3 shadow-xl sm:-left-8">
              <p className="text-xs font-semibold text-foreground">
                Learning. Building. Growing.
              </p>
            </div>
          </div>
        </div>

        {/* Scroll indicator */}
        <div className="mt-20 hidden items-center justify-center gap-2 text-muted md:flex">
          <ArrowDown size={16} className="animate-bounce" />

          <span className="text-xs tracking-widest uppercase">
            Scroll to explore
          </span>
        </div>
      </Container>
    </section>
  );
}
