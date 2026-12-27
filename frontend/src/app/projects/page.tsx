import Container from "@/components/ui/Container";
import {
  ExternalLink,
  Plane,
  Globe2,
  ShieldCheck,
  UserRound,
} from "lucide-react";

function GithubIcon({ size = 17 }: { size?: number }) {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 24 24"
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
  );
}

const projects = [
  {
    title: "TerraTrend",
    category: "NASA Space Apps 2026",
    number: "01",
    description:
      "An Earth science analytics platform that helps users explore environmental trends using NASA Earth observation data. It separates long-term trends from seasonal variations through statistical analysis and interactive visualizations.",
    technologies: [
      "JavaScript",
      "FastAPI",
      "NASA Datasets",
      "OLS",
      "Mann-Kendall",
    ],
    icon: Globe2,
    liveUrl: "https://terratrend-1.onrender.com/",
    githubUrl: "",
    status: "Live Project",
  },
  {
    title: "Inkloom AI",
    category: "CodeNexus 2026",
    number: "02",
    description:
      "An intelligent brand governance platform that audits text and visual assets, checks brand colors and WCAG accessibility, generates context-aware rewrites using RAG, and supports human approval workflows.",
    technologies: [
      "React 19",
      "Tailwind CSS",
      "Node.js",
      "Express",
      "MongoDB",
      "Python NLP",
      "RAG",
    ],
    icon: ShieldCheck,
    liveUrl: "https://inkloom-ai-snowy.vercel.app/",
    githubUrl: "https://github.com/Abhimancoder/inkloom-ai",
    status: "Live Project",
  },
  {
    title: "Flyvora – Airfare Price Index",
    category: "Smart India Hackathon 2026",
    number: "03",
    description:
      "APIx is an airfare analytics dashboard prototype designed to explore changes in Indian domestic airfares. It provides an overview of airfare indices, route-level trends, lead-time analysis, airline comparisons and data-quality monitoring using demonstration data.",
    technologies: [
      "HTML",
      "CSS",
      "JavaScript",
      "Tailwind CSS v4",
      "Chart.js",
    ],
    icon: Plane,
    liveUrl: "",
    githubUrl: "",
    status: "Frontend Prototype",
  },
  {
    title: "Pranav – Personal Website",
    category: "Personal Project",
    number: "04",
    description:
      "My personal portfolio website, built to showcase my education, technical skills, projects, certificates and professional journey in web development and AI engineering.",
    technologies: [
      "Next.js",
      "TypeScript",
      "React",
      "Tailwind CSS",
    ],
    icon: UserRound,
    liveUrl: "",
    githubUrl: "",
    status: "In Development",
  },
];

export default function ProjectsPage() {
  return (
    <main className="min-h-screen">
      <section className="pt-16 pb-20 md:pt-24">
        <Container>
          {/* Page Heading */}
          <div className="mx-auto max-w-3xl text-center">
            <span className="text-sm font-semibold uppercase tracking-[0.2em] text-primary">
              My Work
            </span>

            <h1 className="mt-4 text-4xl font-extrabold tracking-tight text-foreground sm:text-5xl">
              Projects & <span className="gradient-text">Experiments</span>
            </h1>

            <p className="mt-6 text-base leading-8 text-muted sm:text-lg">
              A collection of projects where I explore technologies,
              solve practical problems and turn ideas into working
              applications.
            </p>
          </div>

          {/* Project Cards */}
          <div className="mt-14 grid gap-7 md:grid-cols-2">
            {projects.map((project) => {
              const Icon = project.icon;

              return (
                <article
                  key={project.title}
                  className="surface-card group overflow-hidden rounded-2xl border border-border transition-all duration-300 hover:-translate-y-1 hover:border-primary/40 hover:shadow-xl hover:shadow-primary/10"
                >
                  {/* Visual Header */}
                  <div className="relative flex h-48 items-center justify-center overflow-hidden bg-gradient-to-br from-primary/10 via-surface-secondary to-secondary/15">
                    <div className="absolute -right-10 -top-10 h-40 w-40 rounded-full bg-primary/20 blur-3xl" />

                    <div className="relative flex h-20 w-20 items-center justify-center rounded-2xl border border-primary/20 bg-surface/80 text-primary shadow-lg transition-transform duration-300 group-hover:scale-110">
                      <Icon size={38} />
                    </div>

                    <span className="absolute left-5 top-5 rounded-full border border-border bg-surface/80 px-3 py-1.5 text-xs font-medium text-muted">
                      {project.category}
                    </span>

                    <span className="absolute bottom-4 right-5 text-sm font-bold text-muted/60">
                      {project.number}
                    </span>
                  </div>

                  {/* Project Details */}
                  <div className="p-6 sm:p-7">
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <h2 className="text-xl font-bold text-foreground transition-colors group-hover:text-primary">
                        {project.title}
                      </h2>

                      <span className="rounded-full bg-primary/10 px-3 py-1 text-xs font-medium text-primary">
                        {project.status}
                      </span>
                    </div>

                    <p className="mt-4 text-sm leading-7 text-muted">
                      {project.description}
                    </p>

                    {/* Technologies */}
                    <div className="mt-6">
                      <p className="mb-3 text-xs font-semibold uppercase tracking-wider text-muted">
                        Built With
                      </p>

                      <div className="flex flex-wrap gap-2">
                        {project.technologies.map((technology) => (
                          <span
                            key={technology}
                            className="rounded-lg border border-border bg-surface-secondary px-3 py-1.5 text-xs font-medium text-foreground transition-colors hover:border-primary/40 hover:text-primary"
                          >
                            {technology}
                          </span>
                        ))}
                      </div>
                    </div>

                    {/* Project Links */}
                    <div className="mt-7 flex flex-wrap items-center gap-5 border-t border-border pt-5">
                      {project.liveUrl && (
                        <a
                          href={project.liveUrl}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="inline-flex items-center gap-2 text-sm font-semibold text-primary transition-colors hover:text-secondary"
                        >
                          Live Demo
                          <ExternalLink size={16} />
                        </a>
                      )}

                      {project.githubUrl && (
                        <a
                          href={project.githubUrl}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="inline-flex items-center gap-2 text-sm font-semibold text-muted transition-colors hover:text-primary"
                        >
                          <GithubIcon size={17} />
                          Source Code
                          <ExternalLink size={14} />
                        </a>
                      )}

                      {!project.liveUrl && !project.githubUrl && (
                        <span className="text-xs font-medium text-muted">
                          More details coming soon
                        </span>
                      )}
                    </div>
                  </div>
                </article>
              );
            })}
          </div>
        </Container>
      </section>
    </main>
  );
}