import Container from "@/components/ui/Container";
import { GraduationCap, Code2, BrainCircuit, Rocket } from "lucide-react";

const highlights = [
  {
    icon: GraduationCap,
    title: "Education",
    description:
      "B.Tech in Computer Science & Engineering (Data Science & AI).",
  },
  {
    icon: Code2,
    title: "Web Development",
    description: "Building modern and responsive web applications.",
  },
  {
    icon: BrainCircuit,
    title: "AI Engineering",
    description: "Exploring LLMs, RAG, AI agents and intelligent applications.",
  },
  {
    icon: Rocket,
    title: "Growth Mindset",
    description:
      "Learning by building projects and solving real-world problems.",
  },
];

export default function About() {
  return (
    <section id="about" className="pt-12 pb-16 md:pt-16 md:pb-20">
      <Container>
        <div className="mx-auto max-w-3xl text-center">
          <span className="text-sm font-semibold uppercase tracking-[0.2em] text-primary">
            Get to know me
          </span>

          <h2 className="mt-4 text-3xl font-extrabold tracking-tight text-foreground sm:text-4xl md:text-5xl">
            About <span className="gradient-text">Me</span>
          </h2>

          <p className="mt-6 text-base leading-8 text-muted sm:text-lg">
            I am a Computer Science student specializing in Data Science and AI,
            with a strong interest in web development and AI engineering. I
            enjoy turning ideas into practical applications, exploring new
            technologies, and continuously improving my development skills.
          </p>
        </div>

        <div className="mt-10 grid gap-5 sm:grid-cols-2 lg:grid-cols-4">
          {highlights.map((item) => {
            const Icon = item.icon;

            return (
              <div
                key={item.title}
                className="surface-card group rounded-2xl border border-border p-6 transition-all duration-300 hover:-translate-y-2 hover:border-primary/40 hover:shadow-xl hover:shadow-primary/10"
              >
                <div className="mb-5 flex h-12 w-12 items-center justify-center rounded-xl bg-gradient-to-br from-primary/15 to-secondary/15 text-primary transition-transform duration-300 group-hover:scale-110">
                  <Icon size={24} />
                </div>

                <h3 className="text-lg font-bold text-foreground">
                  {item.title}
                </h3>

                <p className="mt-3 text-sm leading-7 text-muted">
                  {item.description}
                </p>
              </div>
            );
          })}
        </div>
      </Container>
    </section>
  );
}
