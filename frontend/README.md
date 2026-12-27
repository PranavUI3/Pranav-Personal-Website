# Pranav Sharma — Personal Developer Portfolio

A modern, responsive personal portfolio built with **Next.js (App Router)**, **TypeScript**, and **Tailwind CSS**. Designed with a dual dark/light theme system, clean glassmorphic UI components, and an architecture ready for future backend and AI chatbot integration.

---

## ✨ Features

- **Dark / Light Theme System:** Seamless theme switching powered by `next-themes` with hydration-safe state handling (`useSyncExternalStore`) and CSS design tokens.
- **Responsive Navigation:** Sticky glassmorphic `Navbar` with mobile menu support and internal client-side routing.
- **Hero Section:** Two-column layout featuring a gradient headline, live availability badge, primary CTAs (*Explore Projects*, *Download CV*), inline SVG social links, and a reserved profile photo frame.
- **Reusable UI Components:** Modular `Container`, `Button`, and `ThemeToggle` components for consistent spacing and styling across pages.
- **Planned Architecture:** Prepared for multi-page expansion (About, Projects, Certificates, Resume, Contact) plus a future backend/AI portfolio assistant integration.

---

## 🛠️ Tech Stack

- **Framework:** [Next.js](https://nextjs.org/) (App Router)
- **Language:** TypeScript
- **Styling:** Tailwind CSS
- **Theming:** `next-themes`
- **Icons:** `lucide-react` + inline SVGs for brand icons
- **Linting:** ESLint (React 19 / Next.js rules)

---

## 📂 Project Structure

```text
Pranav-Personal-Website/
├── frontend/
│   ├── public/
│   │   └── documents/
│   │       └── resume.pdf        # Downloadable CV
│   ├── src/
│   │   ├── app/
│   │   │   ├── globals.css       # Design tokens & utility styles
│   │   │   ├── layout.tsx        # Root layout & ThemeProvider wrapper
│   │   │   └── page.tsx          # Homepage
│   │   └── components/
│   │       ├── layout/
│   │       │   └── Navbar.tsx
│   │       ├── sections/
│   │       │   └── Hero.tsx
│   │       ├── ui/
│   │       │   ├── Button.tsx
│   │       │   ├── Container.tsx
│   │       │   └── ThemeToggle.tsx
│   │       └── ThemeProvider.tsx
│   ├── next.config.ts
│   ├── package.json
│   └── tsconfig.json
├── .gitignore
└── README.md