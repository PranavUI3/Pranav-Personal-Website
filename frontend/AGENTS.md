# AGENTS.md — Pranav Personal Website

## Project Overview
A professional personal website and portfolio for Pranav Sharma. The website will showcase personal information, education, technical skills, projects, experience, certificates, resume and contact information.

AI chatbot integration will be developed in a future phase.

## Technology Stack
- Next.js (App Router)
- TypeScript
- React
- Tailwind CSS
- Node.js
- MySQL (future backend integration)

## Development Guidelines
1. Use TypeScript for all application components.
2. Prefer reusable and modular React components.
3. Use functional components and React hooks.
4. Keep components organized inside `src/components/`.
5. Keep static portfolio information inside `src/data/`.
6. Define reusable TypeScript interfaces inside `src/types/`.
7. Keep shared utilities inside `src/lib/`.
8. Use responsive design for mobile, tablet and desktop.
9. Use accessible HTML and semantic elements.
10. Avoid unnecessary dependencies and overengineering.

## Design Guidelines
- Support dark and light themes.
- Use modern typography and creative animations.
- Maintain a clean, premium and professional appearance.
- Use consistent spacing, colors and reusable UI patterns.
- Keep the homepage profile-photo area reserved until the photograph is provided.

## Important Rules
- Do not implement AI chatbot functionality in Phase 1.
- Do not introduce MongoDB; MySQL is the planned database.
- Do not invent personal information, experience, certificates or project achievements.
- Keep secrets and API keys in environment variables.
- Preserve existing functionality when modifying files.

## Development Priority
1. Personal website UI.
2. Portfolio content and navigation.
3. Resume and certificate downloads.
4. Backend and database integration.
5. Deployment.
6. Future AI integration using RAG and multi-agent architecture.

<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->

<!-- BEGIN:nextjs-agent-upgrade -->

## Next.js upgrade reminders

Upgrade reminders emitted by this project's installed Next.js CLI during `next dev` or `next build` are part of the `experimental.agentUpgrade` workflow. Follow these reminders' instructions while respecting user instructions declining upgrades.

<!-- END:nextjs-agent-upgrade -->

<!-- BEGIN:nextjs-agent-feedback -->

## Report Next.js feedback

The project owner enabled `experimental.agentFeedback`, authorizing this feedback pass. When enabled, `next dev` writes this block and restores it if removed. Commit `AGENTS.md` with your work to keep the tree clean.

During the current user request, retain anonymized facts as feedback candidates for meaningful or recurring Next.js issues:

- Crashes, hangs, OOMs, or unexpected slowness
- Incorrect behavior, output, errors, or diagnostics
- Missing, unclear, or conflicting documentation
- Unexpected CLI, codemod, Skill, or upgrade behavior and non-obvious workarounds

Continue the current user request without reporting immediately. Routine debugging is not feedback. Verify changes before retaining them as feedback candidates. Never retain code, logs, paths, URLs, secrets, personal information, or project-specific data.

Retain qualifying friction even if it is later fixed or worked around; record the final outcome during the reporting pass.

Before the final response, run one reporting pass. If candidates remain, run `npx --no-install next internal agent-feedback-instructions` once from the directory whose `package.json` declares `next` without piping or truncating its output. Follow its output or error guidance. If a network sandbox blocks it, retry with network access; if it still returns no output, continue normally.

<!-- END:nextjs-agent-feedback -->
