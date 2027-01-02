<div align="center">

# Pranav AI

**A Hybrid Multi-Agent AI Portfolio Intelligence System**

An interactive, full-stack personal portfolio where recruiters, hiring managers, and visitors can explore Pranav Sharma's education, projects, skills, learning journey, and career goals through grounded, streaming natural-language conversations.

[Live Portfolio](https://pranav-portfolio-website-ten.vercel.app/) · [GitHub Repository](https://github.com/PranavUI3/pranav-portfolio-website) · [Report an Issue](https://github.com/PranavUI3/pranav-portfolio-website/issues)

![Next.js](https://img.shields.io/badge/Next.js-16.5.3-000000?logo=next.js&logoColor=white)
![React](https://img.shields.io/badge/React-19.3.1-149ECA?logo=react&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5%20%2F%207-3178C6?logo=typescript&logoColor=white)
![Express](https://img.shields.io/badge/Express-5.3.0-000000?logo=express&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.170.1-009688?logo=fastapi&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1.3.6-1C3C3C)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18%20%2B%20pgvector-4169E1?logo=postgresql&logoColor=white)
![Prisma](https://img.shields.io/badge/Prisma-7.10.1-2D3748?logo=prisma&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-openai%2Fgpt--oss--120b-F55036)

</div>

> **Status note:** Local development and end-to-end API flows are verified against PostgreSQL 18 + `pgvector`. Live frontend hosting is configured for Vercel (`https://pranav-portfolio-website-ten.vercel.app/`), and `neon.ts` configures Neon PostgreSQL branching. Full production deployment status of the Express and FastAPI Render services and root repository license **require owner confirmation** (see [Deployment](#deployment) and [Author & License](#credits-and-author)).

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Application Flow](#application-flow)
- [Multi-Agent Architecture](#multi-agent-architecture)
- [Database Design](#database-design)
- [API Reference](#api-reference)
- [Project Structure](#project-structure)
- [Installation & Local Setup](#installation--local-setup)
- [Environment Variables](#environment-variables)
- [Deployment](#deployment)
- [Security & Reliability](#security--reliability)
- [Product Requirements Document (PRD)](#product-requirements-document-prd)
- [Design & UI/UX](#design--uiux)
- [Testing & Troubleshooting](#testing--troubleshooting)
- [Future Improvements](#future-improvements)
- [Credits and Author](#credits-and-author)

---

## Overview

Traditional developer portfolios present static pages that force visitors to skim resumes and project cards to answer specific questions such as *"What did you personally build vs. your teammates?"* or *"Which backend stack powers this project?"*

**Pranav AI** solves this by pairing a responsive Next.js portfolio with a grounded, multi-agent AI assistant backed by Retrieval-Augmented Generation (RAG). Visitors can still browse standard pages (`/`, `/about`, `/projects`, `/certificates`, `/contact`), or open `/assistant` to ask questions in natural language and receive concise, Markdown-formatted, token-streamed answers rooted in a structured knowledge base and strict factual ownership rules.

---

## Features

All items below are verified in the current repository:

- **Interactive Portfolio Pages** — Home, About, Projects, Certificates, Contact, and `/assistant` chat interface with light/dark theme switching.
- **Multi-Agent Orchestration (LangGraph)** — A supervisor agent classifies each visitor query and dispatches one or more specialist agents (`profile_agent`, `projects_agent`, `learning_agent`, `career_agent`) in parallel via LangGraph `Send`.
- **Grounded Result Aggregation** — A deferred aggregator node synthesizes specialist outputs, deduplicates overlapping points, enforces project contribution boundaries, and overrides stale architecture references using shared authoritative facts (`grounding_context.py`).
- **Retrieval-Augmented Generation (RAG)** — PyMuPDF extracts text from `Pranav-Knowledge-Base.pdf`, a hierarchical section parser preserves parent-project context across PDF page boundaries, FastEmbed produces 384-dimensional L2-normalized embeddings, and PostgreSQL `pgvector` performs cosine similarity search.
- **Unified PostgreSQL + `pgvector` Storage** — Application persistence (`public."Conversation"`, `public."Message"`) and vector embeddings (`rag.knowledge_chunks`) share one PostgreSQL database with schema separation to prevent Prisma drift.
- **Real-Time Streaming (SSE)** — Responses stream progressively from LangGraph (`streaming_graph.astream`) through FastAPI Server-Sent Events (SSE) and Express SSE proxying directly into the Next.js chat UI.
- **Persistent Conversation History** — Express persists `USER` and completed `ASSISTANT` messages in PostgreSQL via Prisma. The browser stores only the active conversation ID in `localStorage` and restores full history on refresh via `GET /api/conversations/:id`.
- **Responsive Desktop & Mobile UX** — Fixed desktop sidebar, accessible slide-in mobile drawer (`Escape` key, backdrop tap, scroll lock), auto-resizing `<textarea>` composer, horizontal scrollable suggestion chips on mobile, and Markdown/GFM rendering (`react-markdown` + `remark-gfm`).
- **Defensive Error Handling** — Validates conversation IDs and request bodies, clears stale/deleted conversation IDs from `localStorage`, strips optional Markdown fences around supervisor JSON, handles empty/error stream states, and closes the PostgreSQL connection pool gracefully on FastAPI shutdown.

---

## Technology Stack

Versions reflect the actual `package.json` and `backend/python/requirements.txt` manifests.

### Frontend (`frontend/`)

| Technology | Version | Role in Pranav AI |
|---|---|---|
| **Next.js** | `16.5.3` | App Router framework with Turbopack for portfolio pages and the `/assistant` client interface |
| **React** | `19.3.1` | Component rendering, hooks, streaming token state updates, and drawer lifecycle |
| **TypeScript** | `^5` | Static typing for page components, API payloads, and message normalization |
| **Tailwind CSS** | `4.3.3` | Utility-first responsive layout, dark/light theming, safe-area padding, and mobile-first styling |
| **react-markdown** + **remark-gfm** | `^10.1.0` / `^4.0.1` | Renders streamed assistant Markdown headings, lists, bold text, links, and code blocks |
| **next-themes** | `^0.4.6` | Class-based dark and light theme toggling |
| **lucide-react** / **lucide-brands** / **react-icons** | `^1.96.0` / `^1.2.0` / `^5.7.0` | UI, navigation, and social profile icons |

### Backend API (`backend/`)

| Technology | Version | Role in Pranav AI |
|---|---|---|
| **Node.js** | ES Module (`"type": "module"`) | Runtime for the Express REST & SSE proxy server (local dev verified on `v24.16.0`) |
| **Express.js** | `^5.3.0` | Exposes `/api/health` and `/api/conversations` endpoints and proxies SSE streams from FastAPI |
| **TypeScript** | `^7.1.2` | Strictly typed controllers, routes, Prisma client config, and AI service client (`NodeNext`) |
| **Prisma ORM** + **`@prisma/adapter-pg`** | `^7.10.1` | Manages the `public` schema (`Conversation`, `Message`) and typed database access via the PostgreSQL driver adapter |
| **pg** | `^8.23.1` | Underlying Node.js PostgreSQL driver used by `PrismaPg` |
| **helmet** & **cors** | `^9.0.0` / `^2.8.6` | Security HTTP headers and explicit origin allowlist for the Next.js frontend |
| **dotenv** | `^18.0.10` | Loads environment variables for server runtime and `prisma.config.ts` |
| **tsx** | `^4.23.16` | Development watch runner (`tsx watch src/server.ts`) |

> Note: `express-rate-limit` (`^8.7.6`) and `zod` (`^4.6.7`) are listed in `backend/package.json` but are not currently imported or wired into Express middleware/routes.

### AI Service (`backend/python/`)

| Technology | Version | Role in Pranav AI |
|---|---|---|
| **Python** | `3.14.5` (local `.venv`) | Runtime for FastAPI, LangGraph, PDF ingestion, and RAG retrieval |
| **FastAPI** + **Uvicorn** | `0.170.1` / `0.58.0` | Serves `/`, `/health`, `/api/v1/chat`, and `/api/v1/chat/stream`; pre-warms FastEmbed during lifespan startup |
| **LangGraph** | `1.3.6` | Orchestrates the supervisor, conditional parallel `Send` dispatch, specialist agents, and deferred aggregator |
| **langchain-core** | `1.9.8` | Core LangGraph runtime dependency |
| **Groq SDK** (`AsyncGroq`) | `1.7.0` | Async LLM inference and streaming using `openai/gpt-oss-120b` |
| **FastEmbed** | `0.10.1` | Generates local ONNX embeddings (`sentence-transformers/all-MiniLM-L6-v2`, 384-dim, L2-normalized) |
| **PyMuPDF** (`pymupdf`) | `2.3` | Extracts page-numbered text from `Pranav-Knowledge-Base.pdf` |
| **tiktoken** | `0.14.0` | Token-aware chunking (`cl100k_base`, 500-token chunks, 75-token overlap) |
| **psycopg** + **psycopg-pool** | `3.3.11` / `3.3.4` | PostgreSQL 3 driver and thread-safe connection pool (`min_size=1`, `max_size=10`) for RAG operations |
| **pgvector** | `0.5.1` | Registers the PostgreSQL `vector` adapter and wraps 384-dim embeddings for inserts and cosine queries |
| **Pydantic** | `2.14.4` | Request/response schema validation (`ChatRequest`, `ChatResponse`) |

### Database & Vector Storage

- **PostgreSQL 18** — Single relational and vector database (`pranav_ai` locally; Neon PostgreSQL configured for cloud branching via `neon.ts`).
- **Prisma (`public` schema)** — Manages `Conversation` and `Message` tables and SQL migrations.
- **`pgvector` (`rag` schema)** — Stores `rag.knowledge_chunks` with `embedding vector(384)` and cosine distance search (`<=>`).

> **Historical note:** Earlier iterations used MySQL (relational) and Qdrant (vectors). The active codebase uses **PostgreSQL 18 + `pgvector`** exclusively. Any legacy Qdrant files that remain in a developer's local working directory are ignored by Git and are not imported or used at runtime.

### Deployment & Infrastructure

| Service | Platform | Status in Repository |
|---|---|---|
| Frontend (`frontend/`) | **Vercel** | Live URL referenced in `backend/src/app.ts` CORS allowlist (`https://pranav-portfolio-website-ten.vercel.app`) |
| Express Backend (`backend/`) | **Render** | Planned/user-specified host; no `render.yaml` or `Dockerfile` present in repo *(confirm live URL)* |
| Python AI Service (`backend/python/`) | **Render** | Planned/user-specified host; no `render.yaml` or `Dockerfile` present in repo *(confirm live URL)* |
| Managed PostgreSQL | **Neon PostgreSQL** | `neon.ts` (`@neon/config`, `@neon/env`) present in root (`auth: false`, 7-day TTL for non-default branches) *(confirm production pgvector enablement)* |

---

## System Architecture

```mermaid
flowchart LR
    User["Browser Visitor\n(Desktop / Mobile)"]
    Frontend["Next.js Frontend\nfrontend/ (:3000)\nlocalStorage: active ID"]
    Express["Express API Proxy\nbackend/ (:5000)\nPrisma Client"]
    FastAPI["FastAPI AI Service\nbackend/python/ (:8000)\nFastEmbed + LangGraph"]
    Groq["Groq API\nopenai/gpt-oss-120b"]

    subgraph Postgres["PostgreSQL 18 Database (pranav_ai / Neon)"]
        Public["public schema\n(Prisma-managed)\nConversation · Message"]
        Rag["rag schema\n(Python-managed)\nknowledge_chunks · vector(384)"]
    end

    User -->|"HTTP / SSE"| Frontend
    Frontend -->|"REST + SSE\n/api/conversations"| Express
    Express -->|"PrismaPg"| Public
    Express -->|"POST /api/v1/chat\nPOST /api/v1/chat/stream"| FastAPI
    FastAPI -->|"psycopg3 pool\npgvector cosine distance"| Rag
    FastAPI -->|"AsyncGroq\nGenerate / Stream"| Groq
```

### Why Separate Node.js and Python Services?

1. **Clear Responsibility Boundary** — Express owns HTTP security headers, CORS, REST validation, Prisma migrations, and conversation/message persistence. FastAPI owns the AI/ML ecosystem (LangGraph, FastEmbed ONNX inference, PyMuPDF, `tiktoken`, and `pgvector` retrieval).
2. **Independent Scaling & Lifecycle** — FastAPI pre-warms the embedding model once in its lifespan hook and maintains a `psycopg_pool` connection pool without blocking Express's lightweight event loop.
3. **Clean Schema Ownership** — Prisma strictly manages the `public` schema while Python strictly manages the `rag` schema inside the same PostgreSQL database, eliminating Prisma migration drift around `vector(384)` columns.

---

## Application Flow

### 1. Chat & Streaming Flow

1. Visitor enters a question or taps a suggested question on `/assistant`.
2. If no active conversation ID exists, the frontend calls `POST /api/conversations`, stores the returned integer ID in `localStorage` (`pranav_ai_active_conversation_id`), and updates React state (deduplicated with `creatingConversationPromiseRef`).
3. Frontend calls `POST /api/conversations/:id/messages/stream` with `{ content }`.
4. Express validates the numeric conversation ID and non-empty content, confirms the conversation exists in PostgreSQL, and saves the `USER` message via `prisma.message.create`.
5. Express calls FastAPI `POST /api/v1/chat/stream` with `{ question, conversation_id }`.
6. FastAPI executes `streaming_graph.astream(initial_state, stream_mode=["custom", "updates"])`:
   - The **Supervisor** classifies intent via Groq (`temperature=0.1`), strips optional Markdown code fences, validates agent names, and selects relevant specialist agents.
   - **Specialist agents** run in parallel via LangGraph `Send`. Each agent queries `rag.knowledge_chunks` using FastEmbed + `pgvector` cosine similarity and calls Groq with grounded system prompts and shared `grounding_context.py` facts.
   - The deferred **Aggregator** collects all specialist outputs and streams tokens via `get_stream_writer()`.
7. FastAPI emits SSE frames (`data: {"token": "..."}` and `data: [DONE]`). Express forwards token frames immediately to the browser.
8. Once the stream finishes with non-empty output, Express saves the complete `ASSISTANT` message in PostgreSQL and emits `data: {"done": true, "messageId": <id>}`.
9. The frontend appends streamed tokens into ReactMarkdown and attaches the persisted `messageId` without remounting the message bubble.

### 2. Conversation Persistence & Restoration Flow

- **PostgreSQL** is the sole source of truth for conversation messages. `localStorage` stores **only** the active conversation ID (`pranav_ai_active_conversation_id`).
- On `/assistant` mount:
  1. Reads and validates the saved ID as a positive safe integer (invalid strings are removed).
  2. Issues `GET /api/conversations/:id` with an `AbortController`.
  3. On `400`/`404` or malformed IDs, clears `localStorage` gracefully without crashing.
  4. On `200`, sorts messages chronologically (`createdAt` ascending, `id` tie-breaker), deduplicates by message `id`, maps `USER` → `user` and `ASSISTANT` → `assistant`, and renders them.
- **Race-condition safety**: `isRestoringRef`, `hasStartedSendingRef`, `isSendingRef`, and `isMountedRef` prevent overlapping history fetches from overwriting new messages, disable send/suggestion buttons briefly during initial restore, and ignore late callbacks after unmount.

### 3. RAG Ingestion & Retrieval Flow

> **Note:** Ingestion is currently executed offline via Python scripts (`python -m tests.test_indexing`). There is no HTTP document-upload or ingestion endpoint.

1. **PDF Loading (`pdf_loader.py`)** — PyMuPDF extracts text per page with 1-indexed page numbers from `backend/python/knowledge_base/Pranav-Knowledge-Base.pdf`.
2. **Document Metadata (`document_metadata.py`)** — Extracts `document_version` and `last_updated` from page 1 via regex, sets `source_type: "pdf"`, and computes a SHA-256 `content_hash`.
3. **Hierarchical Chunking (`chunker.py`)** — Strips running headers/footers, recognizes major and nested numbered headings across page boundaries, ignores `(continued)` markers, merges cross-page continuations (e.g., `4.1 Pranav AI` across pages 2–3), links nested Flyvora implementation subsections to `parent_section`, prepends section/parent headings into chunk text, tokenizes with `tiktoken` (`cl100k_base`, `chunk_size=500`, `overlap=75`), and builds deterministic unique `chunk_id`s.
4. **Embedding Generation (`embedding_service.py`)** — FastEmbed (`sentence-transformers/all-MiniLM-L6-v2`, `threads=1`) embeds texts into 384-dimensional vectors and applies L2 normalization.
5. **Indexing (`indexer.py`)** — Derives deterministic UUIDv5 primary keys from `chunk_id` and upserts rows into `rag.knowledge_chunks` using `INSERT ... ON CONFLICT (chunk_id) DO UPDATE`.
6. **Retrieval (`retriever.py`)** — Embeds the query, optionally scopes project questions to matching `section` or `metadata->>'parent_section'` using `ILIKE ANY(...)` (with `exclude_patterns` keeping stale grounding rules out of `pranav_ai` project queries, and `project_scoped=False` on profile/learning/career agents). Unfiltered queries exclude cover-page `'General'` rows. Ranks results by cosine similarity `1 - (embedding <=> query_vector)`, filters by threshold (`0.45` default; `0.30` scoped specifically to Flyvora), deduplicates by UUID, and caps total results.
7. **Context Injection** — Each specialist agent injects retrieved chunk text into its Groq prompt alongside shared authoritative rules from `grounding_context.py`.

---

## Multi-Agent Architecture

```mermaid
flowchart TD
    Start(["START"]) --> Supervisor["supervisor_node\nGroq (temp 0.1) · JSON intent classifier\nStrips code fences · Deduplicates"]
    Supervisor --> Router{"route_to_agents\n(LangGraph Send)"}

    Router -->|"profile_agent"| Profile["profile_agent\nEducation, academics, skills\nproject_scoped=False · limit=6"]
    Router -->|"projects_agent"| Projects["projects_agent\nProjects, stacks, ownership\nproject_scoped=True · limit=3"]
    Router -->|"learning_agent"| Learning["learning_agent\nCourses, events, AI journey\nproject_scoped=False · limit=6"]
    Router -->|"career_agent"| Career["career_agent\nCareer goals, internship status\nproject_scoped=False · limit=6"]
    Router -->|"No valid agents"| Fallback["fallback_node\nPolite rephrase message"]

    Profile -->|"agent_results\n(operator.add)"| Aggregator["aggregator_node /\nstream_aggregator_node\n(defer=True)"]
    Projects -->|"agent_results\n(operator.add)"| Aggregator
    Learning -->|"agent_results\n(operator.add)"| Aggregator
    Career -->|"agent_results\n(operator.add)"| Aggregator

    Aggregator --> End(["END"])
    Fallback --> End
```

### State & Parallelism

- **`AgentState` (`app/graph/state.py`)**: `question`, `conversation_id`, `intent`, `selected_agents`, `agent_results` (annotated with `operator.add` reducer to safely collect parallel specialist outputs), and `final_answer`.
- **Parallel Execution (`app/graph/router.py` & `builder.py`)**: `route_to_agents` returns a list of `Send(agent, state)` commands so multiple selected specialists execute concurrently, and the aggregator waits for all of them via `defer=True`.
- **Two Compiled Graphs**: `graph` (non-streaming, used by `POST /api/v1/chat`) and `streaming_graph` (streaming, used by `POST /api/v1/chat/stream`).

### Specialist Agents

| Agent | Responsibility | Retrieval Strategy |
|---|---|---|
| **`supervisor_node`** | Classifies visitor intent and selects one or more valid agents; falls back to all 4 agents only if JSON parsing/validation still fails after stripping code fences | None (LLM router only) |
| **`profile_agent`** | Background, SRMU B.Tech degree, semester/CGPA, technical skills without inflating proficiency tiers | Unscoped (`project_scoped=False`), `limit=6`, expanded with SRMU/education/skills keywords |
| **`projects_agent`** | Project details, architecture, live/repo links, and strict personal vs. team ownership rules for Pranav AI, Inkloom AI, TerraTrends, and both Flyvora implementations | Project-scoped (`project_scoped=True`), `limit=3` (Flyvora uses `0.30` threshold scoped strictly to Flyvora chunks) |
| **`learning_agent`** | AI engineering concepts studied vs. implemented, courses, certifications, hackathons/events; distinguishes historical Qdrant from current `pgvector` | Unscoped (`project_scoped=False`), `limit=6`, expanded with achievements/events/courses keywords |
| **`career_agent`** | Career direction, Full-Stack/AI internship interests, and explicit disclosure that Pranav has no completed formal internship | Unscoped (`project_scoped=False`), `limit=6`, expanded with career/education/achievements keywords |
| **`aggregator_node`** / **`stream_aggregator_node`** | Combines specialist outputs into a concise, recruiter-friendly answer (~150 words normally; up to ~200 words for multi-project/Flyvora comparisons) and enforces authoritative facts | Consumes `agent_results` + `grounding_context.py` |

> **Note:** `conversation_id` is accepted in `ChatRequest` and carried through `AgentState`, then echoed back in `ChatResponse`, but LangGraph currently answers each turn independently without loading prior messages into prompt memory.

---

## Database Design

Both Prisma and Python connect to the **same PostgreSQL 18 database** (`pranav_ai` locally) using separate schemas:

- **`public` schema (Prisma-managed)** — `Conversation`, `Message`, and `_prisma_migrations`.
- **`rag` schema (Python-managed)** — `knowledge_chunks` with `pgvector` `vector(384)`. Keeping vector storage outside `public` prevents `prisma migrate` from treating it as drift.

```mermaid
erDiagram
    Conversation ||--o{ Message : "has many (CASCADE)"

    Conversation {
        int id PK "SERIAL autoincrement"
        datetime createdAt "TIMESTAMP(3) default now()"
        datetime updatedAt "TIMESTAMP(3) updatedAt"
    }

    Message {
        int id PK "SERIAL autoincrement"
        int conversationId FK "references Conversation(id)"
        MessageRole role "ENUM('USER', 'ASSISTANT')"
        text content "TEXT NOT NULL"
        datetime createdAt "TIMESTAMP(3) default now()"
    }

    knowledge_chunks {
        uuid id PK "UUIDv5 from chunk_id"
        text chunk_id UK "TEXT UNIQUE NOT NULL"
        text text "TEXT NOT NULL"
        text section "nullable"
        text document_name "nullable"
        int page_number "nullable"
        int section_index "nullable"
        int chunk_index "nullable"
        text document_version "nullable"
        text last_updated "nullable"
        text source_type "nullable"
        text content_hash "SHA-256 hex"
        jsonb metadata "full chunk + parent_section"
        vector_384 embedding "pgvector vector(384)"
    }
```

> `knowledge_chunks` resides in the `rag` schema and has no foreign-key relationship to `public."Conversation"` or `public."Message"`.

- **Prisma index**: `Message_conversationId_createdAt_idx` on `("conversationId", "createdAt")` for fast chronological history retrieval.
- **Prisma adapter**: `backend/src/config/prisma.ts` uses `PrismaPg({ connectionString: process.env.DATABASE_URL })`.
- **Prisma CLI config**: `backend/prisma.config.ts` resolves `DIRECT_URL ?? DATABASE_URL` (supporting direct, non-pooled connections for migrations on hosts such as Neon) and optional `SHADOW_DATABASE_URL`.
- **Python access**: `app/rag/vector_store.py` strips Prisma-only `?schema=` query parameters from `DATABASE_URL`, opens a lazy thread-safe `psycopg_pool.ConnectionPool`, and registers the `pgvector` adapter via `pgvector.psycopg.register_vector`.

---

## API Reference

### Express Backend (`http://localhost:5000`)

| Method | Endpoint | Purpose | Request Body | Response / Status |
|---|---|---|---|---|
| `GET` | `/api/health` | Service health check | — | `200`: `{ success, message, timestamp }` |
| `POST` | `/api/conversations` | Create a new conversation | — | `201`: `{ success, message, data: Conversation }` |
| `GET` | `/api/conversations/:id` | Retrieve conversation + messages ordered by `createdAt` asc | — | `200`: `{ success, data: { ...Conversation, messages } }`; `400` invalid ID; `404` not found |
| `GET` | `/api/conversations/:id/messages` | List messages for a conversation | — | `200`: `{ success, count, data: Message[] }`; `400`/`404` on invalid/missing ID |
| `POST` | `/api/conversations/:id/messages` | Save user message, invoke FastAPI `/api/v1/chat`, save assistant answer | `{ "content": "string" }` | `201`: `{ success, message, data: { userMessage, assistantMessage } }`; `502` if AI service unavailable (returns saved `userMessage`) |
| `POST` | `/api/conversations/:id/messages/stream` | Save user message, stream AI response via SSE, save completed assistant answer | `{ "content": "string" }` | `200 text/event-stream` with `{"token":"..."}`, `{"done":true,"messageId":<id>}`, or `{"error":"..."}`; `502` if FastAPI unreachable |
| `DELETE` | `/api/conversations/:id/messages` | Delete all messages inside a conversation | — | `200`: `{ success, message, deletedCount }`; `400`/`404` on invalid/missing ID |

### Python FastAPI AI Service (`http://127.0.0.1:8000`)

| Method | Endpoint | Purpose | Request Body | Response / Status |
|---|---|---|---|---|
| `GET` | `/` | Root welcome endpoint | — | `200`: `{ success: true, message: "Welcome to Pranav AI!" }` |
| `GET` | `/health` | AI service health check | — | `200`: `{ success: true, service: "Pranav AI", status: "healthy" }` |
| `POST` | `/api/v1/chat` | Non-streaming multi-agent LangGraph chat | `{ "question": "1..2000 chars", "conversation_id"?: "string \| null" }` | `200`: `{ success, conversation_id, answer, agent }` |
| `POST` | `/api/v1/chat/stream` | Streaming multi-agent LangGraph chat (SSE) | `{ "question": "1..2000 chars", "conversation_id"?: "string \| null" }` | `200 text/event-stream` emitting `data: {"token":"..."}`, fallback `final_answer`, `data: [DONE]`, or `data: {"error":"AI response generation failed."}` |

### SSE Streaming Format & Error Handling

Both FastAPI and Express use `Content-Type: text/event-stream` with `Cache-Control: no-cache` (`no-cache, no-transform` in Express) and `X-Accel-Buffering: no` (FastAPI):

```text
data: {"token":"Pranav "}

data: {"token":"is "}

data: {"done":true,"messageId":42}
```

- FastAPI sends `data: [DONE]` when its generator completes; Express translates completion into `data: {"done":true,"messageId":<id>}` **after** persisting the completed assistant response in PostgreSQL.
- If the AI service emits an empty response or errors mid-stream, Express catches it, sends `data: {"error":"Failed to complete AI response"}`, ends the stream, and does **not** save an incomplete assistant message.

---

## Project Structure

The tree below shows the core tracked repository layout. Lockfiles, editor skill directories (`backend/.agents/`, `backend/.windsurf/`, etc.), `node_modules/`, `.next/`, `.venv/`, `__pycache__/`, build outputs, and `.env*` secret files are omitted for readability.

```text
.
├── README.md                              # Project documentation
├── neon.ts                                # Neon PostgreSQL branch configuration (auth: false)
├── package.json                           # Root @neon/config & @neon/env dependencies
├── .gitignore
├── database-backups/                      # Local database utilities (dump archives are gitignored)
│   └── check_counts.sql
├── frontend/                              # Next.js 16 portfolio & chat UI (:3000)
│   ├── next.config.ts
│   ├── eslint.config.mjs
│   ├── tsconfig.json
│   ├── package.json
│   ├── public/                            # Project images, chat mockup, wireframes, certificate PDFs
│   └── src/
│       ├── app/
│       │   ├── layout.tsx                 # Root layout, Geist fonts, Viewport config, ThemeProvider
│       │   ├── globals.css                # Tailwind v4 theme variables (dark & light modes)
│       │   ├── page.tsx                   # Home page
│       │   ├── about/page.tsx
│       │   ├── projects/page.tsx
│       │   ├── certificates/page.tsx
│       │   ├── contact/page.tsx
│       │   └── assistant/page.tsx         # Streaming chat UI, localStorage ID persistence, composer
│       └── components/
│           ├── assistant/
│           │   ├── ChatHeader.tsx         # Mobile menu toggle, title, AI badge, ThemeToggle
│           │   └── ChatSidebar.tsx        # Desktop sidebar & reusable mobile slide-in drawer
│           ├── layout/
│           │   ├── Navbar.tsx             # Portfolio navigation bar (hidden on /assistant)
│           │   └── SiteShell.tsx
│           ├── providers/ThemeProvider.tsx
│           ├── sections/                  # Hero, About, Skills sections
│           └── ui/                        # Button, Container, ThemeToggle
└── backend/                               # Node.js / Express + Python FastAPI services
    ├── .env.example
    ├── .gitignore
    ├── package.json
    ├── prisma.config.ts                   # Prisma 7 config (DIRECT_URL ?? DATABASE_URL)
    ├── tsconfig.json
    ├── prisma/
    │   ├── schema.prisma                  # PostgreSQL Conversation & Message models
    │   └── migrations/
    │       ├── migration_lock.toml        # provider = "postgresql"
    │       └── 20270101035600_init/
    │           └── migration.sql          # Initial PostgreSQL DDL
    ├── src/
    │   ├── server.ts                      # Express server entrypoint (default port 5000)
    │   ├── app.ts                         # helmet, cors, JSON parser, route mounting
    │   ├── config/prisma.ts               # PrismaClient configured with PrismaPg adapter
    │   ├── routes/
    │   │   ├── conversation.routes.ts
    │   │   └── message.routes.ts
    │   ├── controllers/
    │   │   ├── conversation.controller.ts
    │   │   └── message.controller.ts      # REST + SSE streaming & PostgreSQL persistence
    │   ├── services/
    │   │   ├── ai.service.ts              # Fetch wrappers for FastAPI /chat and /chat/stream
    │   │   └── conversation.service.ts    # Placeholder (currently empty)
    │   └── middleware/
    │       └── error.middleware.ts        # Placeholder (currently empty)
    └── python/                            # FastAPI + LangGraph + RAG service (:8000)
        ├── .env.example
        ├── requirements.txt
        ├── knowledge_base/                # Local only (gitignored): Pranav-Knowledge-Base.pdf
        ├── app/
        │   ├── main.py                    # FastAPI app, lifespan model warm-up & pool shutdown
        │   ├── api/chat.py                # /api/v1/chat & /api/v1/chat/stream
        │   ├── schemas/                   # Pydantic ChatRequest & ChatResponse
        │   ├── llm/groq_client.py         # AsyncGroq generate & stream helpers
        │   ├── graph/
        │   │   ├── state.py               # AgentState TypedDict + operator.add reducer
        │   │   ├── router.py              # Conditional Send dispatch
        │   │   ├── aggregator.py          # Normal & streaming aggregator nodes
        │   │   └── builder.py             # Compiles graph & streaming_graph
        │   ├── agents/
        │   │   ├── grounding_context.py   # Shared authoritative architecture & rule constants
        │   │   ├── supervisor.py          # Intent classifier with code-fence stripping
        │   │   ├── profile_agent.py
        │   │   ├── projects_agent.py
        │   │   ├── learning_agent.py
        │   │   └── career_agent.py
        │   └── rag/
        │       ├── pdf_loader.py          # PyMuPDF extraction
        │       ├── document_metadata.py   # Version/date regex & SHA-256 hash
        │       ├── chunker.py             # Cross-page hierarchical chunking
        │       ├── ingestion.py           # End-to-end PDF -> chunks orchestration
        │       ├── embedding_service.py   # FastEmbed (all-MiniLM-L6-v2, 384-dim)
        │       ├── vector_store.py        # psycopg3 ConnectionPool & pgvector registration
        │       ├── collection_manager.py  # rag.knowledge_chunks DDL & reset helpers
        │       ├── indexer.py             # INSERT ... ON CONFLICT upsert
        │       └── retriever.py           # Project-aware cosine similarity search
        └── tests/                         # Unit, indexing, retrieval, agent, & graph scripts
```

---

## Installation & Local Setup

### Prerequisites

- **Node.js** `20+` (verified on `v24.16.0`) and `npm`
- **Python** `3.14` (local `.venv` uses `3.14.5`; verify `psycopg-binary` wheel compatibility if using another Python version)
- **PostgreSQL 18** with the **`pgvector`** extension installed
- A **Groq API key** (`openai/gpt-oss-120b` access)
- A local PDF placed at `backend/python/knowledge_base/Pranav-Knowledge-Base.pdf` (gitignored)

### 1. Clone the Repository

```powershell
git clone https://github.com/PranavUI3/pranav-portfolio-website.git
cd pranav-portfolio-website
```

### 2. Create the PostgreSQL Database

In `psql` or pgAdmin, create the database and enable `pgvector`:

```sql
CREATE DATABASE pranav_ai;
\c pranav_ai
CREATE EXTENSION IF NOT EXISTS vector;
```

### 3. Configure Environment Variables

Create the three env files using the placeholders documented in [Environment Variables](#environment-variables):

- `backend/.env`
- `backend/python/.env`
- `frontend/.env.local`

### 4. Set Up the Express Backend & Apply Prisma Migrations

> `backend/prisma.config.ts` uses `DIRECT_URL` when set and falls back to `DATABASE_URL`. For local PostgreSQL, `DATABASE_URL` alone is sufficient; for pooled cloud databases (e.g., Neon), set `DIRECT_URL` to the direct (non-pooled) URL before running migrations.

```powershell
cd backend
npm install
npx prisma generate
npx prisma migrate deploy
```

### 5. Set Up the Python FastAPI AI Service & Index the Knowledge Base

```powershell
cd ..\backend\python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Verify PostgreSQL connectivity and pgvector extension (legacy script filename)
python -m tests.test_qdrant_isolated

# Ingest and index the PDF into rag.knowledge_chunks
python -m tests.test_indexing
```

### 6. Install Frontend Dependencies

```powershell
cd ..\..\frontend
npm install
```

### 7. Run All Three Services Locally (3 Terminals)

**Terminal 1 — Python FastAPI AI Service (Port `8000`)**

```powershell
cd backend\python
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

**Terminal 2 — Node.js / Express Backend (Port `5000`)**

```powershell
cd backend
npm run dev
```

**Terminal 3 — Next.js Frontend (Port `3000`)**

```powershell
cd frontend
npm run dev
```

Open `http://localhost:3000/assistant` in your browser.

---

## Environment Variables

Do **not** commit real secrets. All values below are placeholders.

### Frontend (`frontend/.env.local`)

| Variable | Required | Purpose | Example |
|---|---|---|---|
| `NEXT_PUBLIC_API_URL` | Yes | Base URL of the Express backend used by `/assistant` | `http://localhost:5000` |

### Express Backend (`backend/.env`)

| Variable | Required | Purpose | Example |
|---|---|---|---|
| `DATABASE_URL` | Yes | PostgreSQL connection string used by `PrismaPg` at runtime and as the `prisma.config.ts` fallback | `postgresql://USER:PASSWORD@localhost:5432/pranav_ai?schema=public` |
| `DIRECT_URL` | Optional | Preferred direct (non-pooled) PostgreSQL URL read by `prisma.config.ts` for Prisma migrations (`DIRECT_URL ?? DATABASE_URL`) | `postgresql://USER:PASSWORD@localhost:5432/pranav_ai?schema=public` |
| `SHADOW_DATABASE_URL` | Optional | Shadow DB URL for `prisma migrate dev` workflows | `postgresql://USER:PASSWORD@localhost:5432/pranav_ai_shadow?schema=public` |
| `PYTHON_AI_SERVICE_URL` | Yes | Base URL of the FastAPI AI service called by `ai.service.ts` | `http://127.0.0.1:8000` |
| `PORT` | Optional | Express listening port (defaults to `5000`) | `5000` |

> Note: Legacy MySQL placeholders (`DATABASE_HOST`–`DATABASE_NAME`, `PROT`) have been removed from `backend/.env.example` and `DIRECT_URL` has been added.

### Python AI Service (`backend/python/.env`)

| Variable | Required | Purpose | Example |
|---|---|---|---|
| `GROQ_API_KEY` | Yes | API key for Groq LLM inference (`AsyncGroq`) | `your_groq_api_key` |
| `GROQ_MODEL` | Yes | Groq model identifier used by supervisor, specialists, and aggregator | `openai/gpt-oss-120b` |
| `DATABASE_URL` | Yes | PostgreSQL connection string for `rag.knowledge_chunks` (`?schema=` is stripped automatically) | `postgresql://USER:PASSWORD@localhost:5432/pranav_ai` |
| `EMBEDDING_MODEL` | Optional *(currently unused)* | Documented in `.env.example`; `embedding_service.py` currently hardcodes `sentence-transformers/all-MiniLM-L6-v2` | `sentence-transformers/all-MiniLM-L6-v2` |

---

## Deployment

Target architecture specified for Pranav AI:

| Layer | Platform | Notes |
|---|---|---|
| **Frontend** | **Vercel** | Live URL: `https://pranav-portfolio-website-ten.vercel.app/` (already allowlisted in `backend/src/app.ts`) |
| **Express Backend** | **Render** | Build: `npm run build` (`prisma generate && tsc`); Start: `npm start` (`node dist/server.js`) |
| **Python AI Service** | **Render** | Start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT` |
| **Database** | **Neon PostgreSQL** | `neon.ts` is present in the root; requires `pgvector` extension enabled and `rag.knowledge_chunks` indexed |

### Production Configuration Checklist

1. **Vercel (`frontend/`)** — Set `NEXT_PUBLIC_API_URL` to the deployed Express Render URL (Next.js embeds `NEXT_PUBLIC_*` values at build time, so redeploy after changing it).
2. **Render (`backend/`)** — Set `DATABASE_URL` (Neon Postgres with `?schema=public`), optional `DIRECT_URL` (unpooled Neon URL for `prisma migrate deploy`), `PYTHON_AI_SERVICE_URL` (FastAPI Render URL), and `PORT`. Run `npx prisma migrate deploy` against Neon. Ensure the Vercel origin matches `allowedOrigins` in `backend/src/app.ts`.
3. **Render (`backend/python/`)** — Set `GROQ_API_KEY`, `GROQ_MODEL=openai/gpt-oss-120b`, and `DATABASE_URL` (same Neon database; include `sslmode=require` as required by Neon). Run PDF indexing into `rag.knowledge_chunks` once.

> **Verification note:** No `render.yaml`, `vercel.json`, or `Dockerfile` exists in the repository, and the live health of the Render services and Neon database was **not** probed from this environment. Confirm production endpoints before announcing full production availability.

---

## Security & Reliability

### Implemented

- **Secret & Local Data Protection** — Environment files (`.env`, `.env.*`, `.env.local`, `.neon`), knowledge-base PDF files (`backend/python/knowledge_base/*.pdf`), local database dump archives (`database-backups/*.dump`), and local Python storage (`backend/python/storage/`) are excluded via `.gitignore`.
- **HTTP Security Headers** — Express enables `helmet()` globally.
- **Explicit CORS Allowlist** — Express restricts origins to `http://localhost:3000` and `https://pranav-portfolio-website-ten.vercel.app` with allowed methods `GET`, `POST`, `DELETE`.
- **Input & Parameter Validation** — Express validates conversation IDs as positive integers and rejects empty message content. FastAPI validates `ChatRequest.question` (`min_length=1`, `max_length=2000`) via Pydantic.
- **Parameterized SQL** — All Python `psycopg` queries use parameterized placeholders (`%s`) and `pgvector.Vector` / `Jsonb` adapters; Prisma uses parameterized queries by default.
- **Graceful Streaming & Error Handling** — Express handles unreachable FastAPI services (`502`), mid-stream failures (SSE `error` frame without saving partial answers), and malformed/deleted conversation restoration (`400`/`404` cleanup).
- **Resource Lifecycle Management** — FastAPI closes the `psycopg_pool` on shutdown and Express releases SSE stream readers in `finally` blocks.

### Not Yet Wired (Tracked for Future Work)

- Rate limiting middleware (`express-rate-limit` is installed but unused).
- Schema-based Express request validation (`zod` is installed but unused).
- Centralized Express error-handling middleware (`backend/src/middleware/error.middleware.ts` is empty).
- User authentication (`neon.ts` sets `auth: false`; conversations are anonymous browser-scoped sessions).
- Automatic Groq `429` retry/backoff logic inside `groq_client.py`.

---

## Product Requirements Document (PRD)

*This PRD summarizes the product scope and roadmap for technical documentation purposes; items under **Future Roadmap** are not implemented yet.*

- **Product Vision** — Deliver a fast, factually trustworthy AI portfolio assistant that lets recruiters and engineers interrogate Pranav's projects, contributions, skills, and goals interactively.
- **Problem Statement** — Static portfolio sites hide critical nuance (individual vs. team contributions, architectural trade-offs, learning vs. production proficiency) and require manual browsing.
- **Target Users** — Technical recruiters, internship hiring managers, hackathon/project reviewers, and fellow developers.
- **Primary User Stories**
  - As a recruiter, I can ask about Pranav's education, internship status, and core projects and receive concise, honest answers without exaggerated claims.
  - As a developer, I can ask deep questions about individual vs. team contributions (e.g., Inkloom AI microservices, both Flyvora implementations, TerraTrends backend boundary).
  - As a visitor on mobile or desktop, I can refresh the page without losing my active chat history.
- **Functional Requirements (Implemented)** — Multi-agent routing, RAG retrieval over versioned PDF chunks, real-time SSE streaming, PostgreSQL conversation/message persistence, `localStorage`-backed active session restoration, responsive desktop/mobile chat UI with Markdown rendering.
- **Non-Functional Requirements** — Factual grounding (zero invented experience/repos), low-latency progressive token streaming, clean separation of Prisma and vector schemas, responsive layout down to `320px` width without horizontal overflow.
- **Success Criteria** — Accurate retrieval for all documented projects without cross-project leakage; zero duplicate messages across browser reloads; clean `tsc`, ESLint, and Next.js production builds.
- **Current Product Scope** — Single-owner portfolio knowledge base (`v1.4` PDF), anonymous per-browser conversation persistence, four specialist agents, English text queries.
- **Future Roadmap** — See [Future Improvements](#future-improvements).

---

## Design & UI/UX

- **Visual Direction** — Dark-first (`#09090B` / `#111114`) with a matching light mode (`#F7F8FC` / `#FFFFFF`), blue-to-purple gradient accents, subtle ambient glow blobs, and Geist Sans / Geist Mono typography.
- **Portfolio Navigation** — Sticky glassmorphic `Navbar` on `/`, `/about`, `/projects`, `/certificates`, and `/contact` with theme toggle and prominent **Ask AI** CTA; hidden on `/assistant` via `SiteShell.tsx` to give the chat full viewport height.
- **Desktop Chat Layout (`≥768px`)** — Fixed left profile sidebar (`ChatSidebar`), top `ChatHeader` with `AI · PROTOTYPE` badge and theme toggle, scrollable message area (`max-w-3xl`), and bottom composer with wrapped suggestion pills.
- **Mobile Chat Layout (`<768px`)** — Compact header (`h-16`) with hamburger menu opening a reusable slide-in `ChatSidebar` drawer (backdrop tap, close button, nav-link close, `Escape` key, body scroll lock, keyboard-safe `invisible` state), single-row horizontally scrollable suggestion chips, full-width `max-w-[88%]` chat bubbles, `break-words`/`break-all` Markdown wrapping, and safe-area insets.
- **Composer UX** — Borderless translucent bottom fade framing a single elevated pill `<form>` with an auto-resizing `<textarea>` (`Enter` sends, `Shift+Enter` adds a newline, `text-base` on mobile to prevent iOS zoom) and a compact circular `ArrowUp` send button.
- **States** — Clear welcome profile card, restoring-history notice, `"Generating response..."` indicator, progressive Markdown token streaming, and inline error feedback.
- **Design Asset in Repo** — A UI reference image exists at [Pranav Sharma · Portfolio AI chat interface.png](frontend/public/Pranav%20Sharma%20·%20Portfolio%20AI%20chat%20interface.png) *(live app screenshots across desktop/mobile viewports can be added under `docs/` later).*

---

## Testing & Troubleshooting

### Verified Commands

```powershell
# Frontend checks
cd frontend
npx tsc --noEmit
npm run lint
npm run build

# Express backend build (Prisma generate + TypeScript)
cd ..\backend
npm run build

# Python syntax & RAG unit/integration checks
cd python
.\.venv\Scripts\python.exe -m compileall -q app tests
.\.venv\Scripts\python.exe -m tests.test_chunker
.\.venv\Scripts\python.exe -m tests.test_qdrant_isolated
.\.venv\Scripts\python.exe -m tests.test_retrieval
```

Additional standalone scripts in `backend/python/tests/` exercise individual agents, Groq, embeddings, graph execution, and streaming (`test_graph.py`, `test_supervisor.py`, `test_embeddings.py`, `test_groq.py`, `test_streaming.py`, `test_rag_stream.py`, `test_*_agent.py`).

### Common Troubleshooting

| Symptom | Likely Cause | Fix |
|---|---|---|
| `DATABASE_URL is not configured` or `Can't reach database server` | Missing `.env` value, stopped PostgreSQL service, or wrong port/credentials | Verify PostgreSQL 18 is running and `DATABASE_URL` matches your local/Neon credentials |
| `pgvector extension is not installed` | Extension not enabled in `pranav_ai` | Run `CREATE EXTENSION IF NOT EXISTS vector;` in the target database |
| `502 AI streaming service is unavailable` | FastAPI isn't running or `PYTHON_AI_SERVICE_URL` is wrong | Start Uvicorn on `127.0.0.1:8000` and verify `GET http://127.0.0.1:8000/health` |
| `429 rate_limit_exceeded` from Groq | Request hit an account/model quota limit (`RPM`, `TPM`, or `RPD`) | Inspect the error message returned by Groq to see which quota triggered, wait for the reset window, or upgrade your tier. Exact limits vary by Groq account, service tier, and model |

#### Understanding Groq Rate Limits

Because each multi-agent chat turn invokes the supervisor, one or more specialist agents, and the aggregator, quota usage scales with the number of selected agents:

- **RPM (Requests Per Minute)** — Maximum API calls allowed in a rolling minute. Parallel specialist calls can consume several requests in a single turn.
- **TPM (Tokens Per Minute)** — Maximum combined prompt + completion tokens allowed per minute. Large retrieved context chunks and shared grounding prompts count toward TPM.
- **RPD (Requests Per Day)** — Maximum daily API calls allowed for the selected model on your account/tier.

Check your Groq dashboard for the exact active `RPM`, `TPM`, and `RPD` quotas for your account and model.
| Slow first FastAPI startup | FastEmbed downloads/caches ONNX weights on first run | Allow initial startup to complete; subsequent runs reuse the cached model |
| Empty RAG results or outdated stack answers | `rag.knowledge_chunks` is empty or indexed from an older PDF revision | Re-run `python -m tests.test_indexing` after updating `Pranav-Knowledge-Base.pdf` |
| Stream fails mid-response | Network interruption, Groq error, or empty generation | Express sends an SSE `error` frame and skips persisting the incomplete assistant reply; retry the question |

---

## Future Improvements

The following enhancements are **planned / proposed** and not yet implemented:

- **Knowledge Base v1.5 Refresh** — Update `Pranav-Knowledge-Base.pdf` sections `3`, `4.1`, and `8` from historical MySQL/Qdrant wording to PostgreSQL 18 + `pgvector` and re-index (currently overridden at prompt time by `grounding_context.py`).
- **Rate Limiting & Retry Logic** — Wire up `express-rate-limit` on Express endpoints, wire `zod` request validation, populate `error.middleware.ts`, and add exponential backoff / fallback model routing for Groq `429` errors.
- **Conversation Memory** — Pass recent turns from PostgreSQL into LangGraph for true multi-turn follow-up questions.
- **Multi-Conversation Management UI** — Allow visitors to start a "New Chat", view/switch past threads, or clear history via the existing `DELETE /api/conversations/:id/messages` endpoint.
- **Automated Evaluation & Observability** — Add LLM-as-judge / regression evals for factual grounding, retrieval recall@k metrics, structured logging, and request tracing.
- **Environment & Repo Hygiene** — Rename `check_qdrant.py` / `test_qdrant_isolated.py`, archive/remove old local `backend/python/storage/qdrant/` files once backups are confirmed, and wire `EMBEDDING_MODEL` env reading in `embedding_service.py`.
- **Optional Auth & Additional Agents** — Add authentication if personal/admin ingestion endpoints are introduced, and evaluate adding dedicated agents (e.g., resume/availability matcher).

---

## Credits and Author

- **Author:** Pranav Sharma
- **GitHub:** [https://github.com/PranavUI3](https://github.com/PranavUI3)
- **Portfolio:** [https://pranav-portfolio-website-ten.vercel.app/](https://pranav-portfolio-website-ten.vercel.app/)
- **Repository:** [https://github.com/PranavUI3/pranav-portfolio-website](https://github.com/PranavUI3/pranav-portfolio-website)

### License

No root `LICENSE` file is currently present in the repository (`backend/package.json` declares `ISC`, while `frontend/package.json` is marked `private: true`). Add a root `LICENSE` file to specify open-source redistribution terms.
