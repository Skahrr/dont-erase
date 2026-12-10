# DontErase

**The whiteboard that doesn't need a "DO NOT ERASE" sign.**

A real-time collaborative whiteboard for remote teams. Everyone writes at the same time, and when the meeting ends, AI writes the minutes for you: what was discussed, who contributed what, and which tasks were left open.

🇪🇸 [Leer en español](README.es.md)

> 🚧 Work in progress. I'm building this in public while learning Python. Follow along in the [learning log](docs/aprendizaje.md).

## Why this exists

At my old job we held meetings standing in front of a whiteboard, marker in hand. It worked: we were all in the room, ideas flowed, and brainstorming felt natural.

But there was a catch. Nobody wanted to lose what we had come up with, so the board stayed up for days with "DO NOT ERASE" written in the corner. That was our team's memory.

More and more teams work remotely now, and that natural feeling gets lost between video calls and shared docs. I wanted to bring it back from home: a board where everyone writes at once, in real time, and that remembers the meeting for you when it's over.

So nobody has to write "DO NOT ERASE" ever again.

## Features (planned)

- **Real-time collaboration:** multiple people edit the same board, with live cursors and presence.
- **Conflict-free editing:** built on CRDTs (the same idea behind Figma and Notion's multiplayer).
- **Boards and permissions:** owner, editor, viewer; share by link; version history.
- **AI meeting minutes:** summary, contributions by person, and action items with owners, generated from who wrote what and when.
- **"What did I miss?":** a catch-up summary for anyone who joins late.

## Tech stack

| Layer | Tech |
|---|---|
| Frontend | React, TypeScript, Vite, Yjs |
| Backend | Python, FastAPI, WebSockets |
| Data | PostgreSQL, Redis (pub/sub to scale WebSockets) |
| AI | Claude API |
| Infra | Docker, GitHub Actions |
| Testing | pytest, Playwright (multi-browser E2E) |

## Roadmap

- [ ] **Phase 0 · Skeleton:** repo, Docker Compose (Postgres + Redis), README
- [ ] **Phase 1 · Live board:** login, sticky notes and text, real-time sync, cursors, presence
- [ ] **Phase 2 · Sharing:** roles, share links, version history
- [ ] **Phase 3 · AI minutes:** authorship log, meeting summary, action items
- [ ] **Phase 4 · Extras:** freehand drawing, PDF export, sketch-to-diagram

## Run locally

### Requirements

| Tool | macOS | Windows |
|---|---|---|
| [Docker Desktop](https://www.docker.com/products/docker-desktop/) | Download from the website | Download from the website (needs CPU virtualization enabled in BIOS) |
| [uv](https://docs.astral.sh/uv/) (Python projects) | `brew install uv` | `winget install --id=astral-sh.uv -e` |
| [Node.js](https://nodejs.org/) 24+ | `brew install node` | `winget install OpenJS.NodeJS` |

uv installs the right Python version for you.

### Start

```bash
git clone https://github.com/Skahrr/dont-erase.git
cd dont-erase
cp .env.example .env
docker compose up -d   # starts PostgreSQL and Redis
```

### Backend

```bash
cd backend
uv run fastapi dev main.py
```

Then open http://127.0.0.1:8000/health.

Frontend setup will be added once it's built.

## License

[MIT](LICENSE)
