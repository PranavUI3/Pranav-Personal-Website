
type Certificate = {
  title: string;
  category: string;
  issuer: string;
  date: string;
  description: string;
  recognition?: string;
  file: string;
  number: string;
};

const certificates: Certificate[] = [
  {
    number: "01",
    title: "Ultimate Web Development Course 2026",
    category: "Course Completion",
    issuer: "CodeWithHarry",
    date: "21 August 2026",
    description:
      "Successfully completed the Ultimate Web Development Course 2026 – Build Modern Websites, an online course offered through CodeWithHarry.",
    recognition: "Course Completion",
    file: "/certificates/Web-Dev.pdf",
  },
  {
    number: "02",
    title: "NASA Space Apps Challenge 2026",
    category: "Challenge Participation",
    issuer: "NASA Space Apps Challenge",
    date: "14–15 November 2026",
    description:
      "Recognized for outstanding participation and efforts to address challenges we face on Earth and in space.",
    recognition: "Galactic Problem Solver",
    file: "/certificates/NASA.pdf",
  },
  {
    number: "03",
    title: "GDG DevFest Lucknow 2026",
    category: "Community Event",
    issuer: "Google Developer Groups Lucknow",
    date: "14 November 2026",
    description:
      "Participated in DevFest Lucknow 2026, stepping into Builder Mode and engaging with the developer community. The event celebrated curiosity and passion for technology.",
    recognition: "Active Participation",
    file: "/certificates/GDG.pdf",
  },
  {
    number: "04",
    title: "Smart India Hackathon 2026",
    category: "Hackathon",
    issuer: "Shri Ramswaroop Memorial University",
    date: "2026",
    description:
      "Participated in the internal round of Smart India Hackathon 2026, contributing to the university-level selection process.",
    recognition: "Internal Round Participant",
    file: "/certificates/SIH.pdf",
  },
  {
    number: "05",
    title: "CodeX – VIVEKA: The Intelligence 5.0",
    category: "Technical Competition",
    issuer: "Tech Fusion Club, SRMU",
    date: "18–20 February 2026",
    description:
      "Participated in CodeX, a technical competition organized by the Tech Fusion Club during VIVEKA: The Intelligence 5.0 (Techfest 2k26) at SRMU.",
    recognition: "Certificate of Participation",
    file: "/certificates/CodeX.pdf",
  },
];

function CertificateCard({
  certificate,
}: {
  certificate: Certificate;
}) {
  return (
    <article className="group overflow-hidden rounded-2xl border border-slate-200 bg-white/80 shadow-sm transition-all duration-300 hover:-translate-y-1 hover:shadow-xl dark:border-white/10 dark:bg-slate-900/70">
      {/* PDF Preview */}
      <div className="relative h-56 overflow-hidden bg-slate-100 dark:bg-slate-800">
        <iframe
          src={`${certificate.file}#toolbar=0&navpanes=0&scrollbar=0&view=Fit`}
          title={`${certificate.title} preview`}
          className="pointer-events-none h-full w-full border-0"
          loading="lazy"
        />

        <div className="absolute inset-x-0 bottom-0 flex items-center justify-between bg-gradient-to-t from-black/70 to-transparent px-4 pb-3 pt-10">
          <span className="rounded-full border border-white/20 bg-white/15 px-3 py-1 text-xs font-medium text-white backdrop-blur-md">
            {certificate.category}
          </span>
          <span className="text-sm font-semibold text-white">
            {certificate.number}
          </span>
        </div>
      </div>

      {/* Certificate Details */}
      <div className="flex flex-col p-5 sm:p-6">
        <p className="mb-2 text-xs font-semibold uppercase tracking-wider text-blue-600 dark:text-blue-400">
          {certificate.issuer}
        </p>

        <h2 className="text-lg font-bold leading-snug text-slate-900 dark:text-white">
          {certificate.title}
        </h2>

        <p className="mt-2 text-sm text-slate-500 dark:text-slate-400">
          {certificate.date}
        </p>

        <div className="my-4 h-px bg-slate-200 dark:bg-white/10" />

        <p className="text-sm leading-7 text-slate-600 dark:text-slate-300">
          {certificate.description}
        </p>

        {certificate.recognition && (
          <div className="mt-4 rounded-lg bg-blue-50 px-3 py-2 text-sm font-medium text-blue-700 dark:bg-blue-500/10 dark:text-blue-300">
            {certificate.recognition}
          </div>
        )}

        {/* Actions */}
        <div className="mt-6 flex flex-wrap gap-3">
          <a
            href={certificate.file}
            target="_blank"
            rel="noopener noreferrer"
            className="gradient-button inline-flex flex-1 items-center justify-center rounded-lg px-4 py-2.5 text-sm font-semibold text-white transition hover:opacity-90"
          >
            View Certificate ↗
          </a>

          <a
            href={certificate.file}
            download
            className="inline-flex items-center justify-center rounded-lg border border-slate-300 px-4 py-2.5 text-sm font-semibold text-slate-700 transition hover:border-blue-500 hover:text-blue-600 dark:border-white/15 dark:text-slate-200 dark:hover:border-blue-400 dark:hover:text-blue-300"
          >
            Download ↓
          </a>
        </div>
      </div>
    </article>
  );
}

export default function CertificatesPage() {
  return (
    <main className="min-h-screen">
      <section className="container-custom section-padding">
        {/* Page Header */}
        <div className="mx-auto mb-14 max-w-3xl text-center">
          <span className="mb-4 inline-flex rounded-full border border-blue-500/20 bg-blue-500/10 px-4 py-2 text-sm font-medium text-blue-600 dark:text-blue-400">
            My Learning Journey
          </span>

          <h1 className="text-4xl font-bold tracking-tight text-slate-900 dark:text-white md:text-5xl">
            Certificates &{" "}
            <span className="gradient-text">Achievements</span>
          </h1>

          <p className="mt-5 text-base leading-8 text-slate-600 dark:text-slate-400 md:text-lg">
            Every certificate represents a step in my journey of learning,
            building, exploring technology, and participating in
            developer communities and technical events.
          </p>

          <div className="mt-8 flex justify-center gap-8">
            <div>
              <p className="text-3xl font-bold gradient-text">
                {certificates.length}
              </p>
              <p className="mt-1 text-sm text-slate-500 dark:text-slate-400">
                Certificates
              </p>
            </div>

            <div className="h-12 w-px bg-slate-300 dark:bg-white/15" />

            <div>
              <p className="text-3xl font-bold gradient-text">5</p>
              <p className="mt-1 text-sm text-slate-500 dark:text-slate-400">
                Learning Areas
              </p>
            </div>
          </div>
        </div>

        {/* Certificate Grid */}
        <div className="grid grid-cols-1 gap-7 md:grid-cols-2 xl:grid-cols-3">
          {certificates.map((certificate) => (
            <CertificateCard
              key={certificate.number}
              certificate={certificate}
            />
          ))}
        </div>

        {/* Closing Section */}
        <div className="mt-16 rounded-2xl border border-blue-500/20 bg-gradient-to-r from-blue-500/10 via-purple-500/10 to-indigo-500/10 px-6 py-10 text-center md:px-12">
          <h2 className="text-2xl font-bold text-slate-900 dark:text-white">
            Always Learning, Always Building.
          </h2>

          <p className="mx-auto mt-3 max-w-2xl text-sm leading-7 text-slate-600 dark:text-slate-300">
            These achievements are part of my journey. I look forward
            to exploring new technologies, taking on challenges, and
            building meaningful projects.
          </p>
        </div>
      </section>
    </main>
  );
}
