
import Container from "@/components/ui/Container";
import {
  Code2,
  Server,
  Database,
  BrainCircuit,
} from "lucide-react";

const skillGroups = [
  {
    title: "Frontend Development",
    description: "Creating responsive and interactive user interfaces.",
    icon: Code2,
    skills: [
      "HTML",
      "CSS",
      "JavaScript",
      "React.js",
      "Tailwind CSS",
    ],
    learning: ["TypeScript", "Next.js"],
  },
  {
    title: "Backend Development",
    description: "Building server-side applications and APIs.",
    icon: Server,
    skills: [
      "Node.js",
      "Express.js",
      "REST APIs",
      "MongoDB",
      "MySQL",
    ],
    learning: [],
  },
  {
    title: "Programming & Data Science",
    description: "Developing programming logic and working with data.",
    icon: Database,
    skills: [
      "C++",
      "Python",
      "NumPy",
      "Pandas",
      "Matplotlib",
    ],
    learning: [],
  },
  {
    title: "AI Engineering",
    description: "Exploring LLMs and building intelligent applications.",
    icon: BrainCircuit,
    skills: [
      "LLM APIs",
      "Prompt Engineering",
      "RAG",
      "Embeddings",
      "Qdrant",
      "AI Agents",
      "MCP",
      "LangGraph",
    ],
    learning: [],
  },
];

export default function Skills() {
  return (
    <section id="skills" className="section-padding">
      <Container>
        <div className="mx-auto max-w-3xl text-center">
          <span className="text-sm font-semibold uppercase tracking-[0.2em] text-primary">
            My Technical Expertise
          </span>

          <h2 className="mt-4 text-3xl font-extrabold tracking-tight text-foreground sm:text-4xl md:text-5xl">
            Skills & <span className="gradient-text">Technologies</span>
          </h2>

          <p className="mt-6 text-base leading-8 text-muted sm:text-lg">
            Technologies and tools I use while developing projects,
            exploring AI engineering and expanding my technical knowledge.
          </p>
        </div>

        <div className="mt-12 grid gap-6 sm:grid-cols-2">
          {skillGroups.map((group) => {
            const Icon = group.icon;

            return (
              <article
                key={group.title}
                className="surface-card group rounded-2xl border border-border p-6 transition-all duration-300 hover:-translate-y-1 hover:border-primary/40 hover:shadow-xl hover:shadow-primary/10 sm:p-8"
              >
                <div className="flex items-start gap-4">
                  <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-gradient-to-br from-primary/15 to-secondary/15 text-primary transition-transform duration-300 group-hover:scale-110">
                    <Icon size={25} />
                  </div>

                  <div>
                    <h3 className="text-lg font-bold text-foreground">
                      {group.title}
                    </h3>
                    <p className="mt-2 text-sm leading-6 text-muted">
                      {group.description}
                    </p>
                  </div>
                </div>

                <div className="mt-7">
                  <p className="mb-3 text-xs font-semibold uppercase tracking-wider text-muted">
                    Technologies
                  </p>

                  <div className="flex flex-wrap gap-2">
                    {group.skills.map((skill) => (
                      <span
                        key={skill}
                        className="rounded-lg border border-border bg-surface-secondary px-3 py-2 text-xs font-medium text-foreground transition-all duration-200 hover:border-primary/40 hover:bg-primary/10 hover:text-primary"
                      >
                        {skill}
                      </span>
                    ))}
                  </div>
                </div>

                {group.learning.length > 0 && (
                  <div className="mt-6 border-t border-border pt-5">
                    <p className="mb-3 flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-primary">
                      Currently Learning
                    </p>

                    <div className="flex flex-wrap gap-2">
                      {group.learning.map((skill) => (
                        <span
                          key={skill}
                          className="rounded-lg border border-dashed border-primary/40 bg-primary/5 px-3 py-2 text-xs font-medium text-primary"
                        >
                          {skill}
                        </span>
                      ))}
                    </div>
                  </div>
                )}
              </article>
            );
          })}
        </div>
      </Container>
    </section>
  );
}
