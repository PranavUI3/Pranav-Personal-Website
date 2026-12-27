"use client";

import { FormEvent, useState } from "react";

const contactDetails = [
  {
    title: "Email",
    value: "sharmapranav98766@gmail.com",
    href: "mailto:sharmapranav98766@gmail.com",
    icon: "✉",
  },
  {
    title: "LinkedIn",
    value: "Connect with me professionally",
    href: "https://www.linkedin.com/in/pranav-sharma-654886396",
    icon: "in",
  },
  {
    title: "Phone",
    value: "+91 7084061950",
    href: "tel:+917084061950",
    icon: "☎",
  },
  {
    title: "GitHub",
    value: "Explore my projects and code",
    href: "https://github.com/PranavUI3",
    icon: "⌘",
  },
];

export default function ContactPage() {
  const [submitted, setSubmitted] = useState(false);

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    const formData = new FormData(event.currentTarget);

    const name = formData.get("name") as string;
    const email = formData.get("email") as string;
    const subject = formData.get("subject") as string;
    const message = formData.get("message") as string;

    const body = `
Hello Pranav,

Name: ${name}
Email: ${email}

Message:
${message}
    `;

    const mailtoLink =
      `mailto:sharmapranav98766@gmail.com` +
      `?subject=${encodeURIComponent(subject)}` +
      `&body=${encodeURIComponent(body)}`;

    window.location.href = mailtoLink;
    setSubmitted(true);
  }

  return (
    <main className="min-h-screen">
      <section className="container-custom section-padding">
        {/* Header */}
        <div className="mx-auto mb-14 max-w-3xl text-center">
          <span className="mb-4 inline-flex rounded-full border border-blue-500/20 bg-blue-500/10 px-4 py-2 text-sm font-medium text-blue-600 dark:text-blue-400">
            Get In Touch
          </span>

          <h1 className="text-4xl font-bold tracking-tight text-slate-900 dark:text-white md:text-5xl">
            Let&apos;s <span className="gradient-text">Connect</span>
          </h1>

          <p className="mt-3 text-sm leading-7 text-slate-600 dark:text-slate-400">
            I&apos;m always interested in connecting with developers,
            recruiters, and people working on interesting ideas.
          </p>
        </div>

        {/* Main Content */}
        <div className="grid gap-10 lg:grid-cols-2 lg:gap-14">
          {/* Contact Information */}
          <div>
            <h2 className="text-2xl font-bold text-slate-900 dark:text-white">
              Contact Information
            </h2>

            <p className="mt-3 text-sm leading-7 text-slate-600 dark:text-slate-400">
              I am always interested in connecting with developers, recruiters,
              and people working on interesting ideas.
            </p>

            <div className="mt-8 space-y-4">
              {contactDetails.map((item) => (
                <a
                  key={item.title}
                  href={item.href}
                  target={
                    item.title === "LinkedIn" || item.title === "GitHub"
                      ? "_blank"
                      : undefined
                  }
                  rel="noopener noreferrer"
                  className="group flex items-center gap-4 rounded-xl border border-slate-200 bg-white/70 p-4 transition-all hover:-translate-y-1 hover:border-blue-400 hover:shadow-lg dark:border-white/10 dark:bg-slate-900/60 dark:hover:border-blue-400"
                >
                  <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-gradient-to-br from-blue-500 to-purple-600 text-lg font-bold text-white">
                    {item.icon}
                  </div>

                  <div className="min-w-0 flex-1">
                    <h3 className="font-semibold text-slate-900 dark:text-white">
                      {item.title}
                    </h3>
                    <p className="break-all text-sm text-slate-500 dark:text-slate-400">
                      {item.value}
                    </p>
                  </div>

                  <span className="text-blue-500 transition-transform group-hover:translate-x-1">
                    ↗
                  </span>
                </a>
              ))}
            </div>

            {/* Availability */}
            <div className="mt-8 rounded-xl border border-blue-500/20 bg-gradient-to-r from-blue-500/10 to-purple-500/10 p-5">
              <div className="flex items-center gap-2">
                <span className="h-2.5 w-2.5 rounded-full bg-green-500" />
                <h3 className="font-semibold text-slate-900 dark:text-white">
                  Open to Opportunities
                </h3>
              </div>

              <p className="mt-2 text-sm leading-7 text-slate-600 dark:text-slate-300">
                Interested in internships, collaborations, web development, and
                AI engineering opportunities.
              </p>
            </div>
          </div>

          {/* Contact Form */}
          <div className="rounded-2xl border border-slate-200 bg-white/80 p-6 shadow-sm dark:border-white/10 dark:bg-slate-900/70 sm:p-8">
            <h2 className="text-2xl font-bold text-slate-900 dark:text-white">
              Send Me a Message
            </h2>

            <p className="mt-2 text-sm text-slate-500 dark:text-slate-400">
              Fill in the details below to start a conversation.
            </p>

            <form onSubmit={handleSubmit} className="mt-7 space-y-5">
              <div>
                <label
                  htmlFor="name"
                  className="mb-2 block text-sm font-medium text-slate-700 dark:text-slate-300"
                >
                  Your Name
                </label>
                <input
                  id="name"
                  name="name"
                  type="text"
                  placeholder="Enter your name"
                  required
                  className="w-full rounded-lg border border-slate-300 bg-transparent px-4 py-3 text-sm text-slate-900 outline-none transition focus:border-blue-500 focus:ring-2 focus:ring-blue-500/20 dark:border-white/15 dark:text-white"
                />
              </div>

              <div>
                <label
                  htmlFor="email"
                  className="mb-2 block text-sm font-medium text-slate-700 dark:text-slate-300"
                >
                  Your Email
                </label>
                <input
                  id="email"
                  name="email"
                  type="email"
                  placeholder="Enter your email"
                  required
                  className="w-full rounded-lg border border-slate-300 bg-transparent px-4 py-3 text-sm text-slate-900 outline-none transition focus:border-blue-500 focus:ring-2 focus:ring-blue-500/20 dark:border-white/15 dark:text-white"
                />
              </div>

              <div>
                <label
                  htmlFor="subject"
                  className="mb-2 block text-sm font-medium text-slate-700 dark:text-slate-300"
                >
                  Subject
                </label>
                <input
                  id="subject"
                  name="subject"
                  type="text"
                  placeholder="What is this regarding?"
                  required
                  className="w-full rounded-lg border border-slate-300 bg-transparent px-4 py-3 text-sm text-slate-900 outline-none transition focus:border-blue-500 focus:ring-2 focus:ring-blue-500/20 dark:border-white/15 dark:text-white"
                />
              </div>

              <div>
                <label
                  htmlFor="message"
                  className="mb-2 block text-sm font-medium text-slate-700 dark:text-slate-300"
                >
                  Your Message
                </label>
                <textarea
                  id="message"
                  name="message"
                  rows={5}
                  placeholder="Write your message here..."
                  required
                  className="w-full resize-none rounded-lg border border-slate-300 bg-transparent px-4 py-3 text-sm text-slate-900 outline-none transition focus:border-blue-500 focus:ring-2 focus:ring-blue-500/20 dark:border-white/15 dark:text-white"
                />
              </div>

              <button
                type="submit"
                className="gradient-button w-full rounded-lg px-6 py-3.5 font-semibold text-white transition hover:opacity-90"
              >
                Send Message ↗
              </button>

              {submitted && (
                <p className="text-center text-sm text-blue-600 dark:text-blue-400">
                  Your email application should open with your message. Please
                  send it from there.
                </p>
              )}
            </form>
          </div>
        </div>
      </section>
    </main>
  );
}
