# TikTok Bot

Your AI co-creator for TikTok. Powered by Google Gemini, it helps you reply to comments, write captions with hashtags, and discover trending video ideas — all in French.

![TikTok Bot](https://img.shields.io/badge/Powered%20by-Gemini%20AI-blue?style=flat-square)
![Stack](https://img.shields.io/badge/Stack-React%20%2B%20Express-black?style=flat-square)

## Features

- **Répondre** — Paste a comment from your TikTok and get a short, friendly reply ready to post
- **Légende** — Describe your video idea and receive a punchy caption + trending hashtags
- **Tendance** — Enter a topic and get 3 structured trending video ideas with titles and descriptions

## Stack

- **Frontend**: React + Vite (TypeScript)
- **Backend**: Express 5 (Node.js, TypeScript)
- **AI**: Google Gemini 2.5 Flash via `@google/genai`
- **Monorepo**: pnpm workspaces
- **Validation**: Zod + OpenAPI codegen (Orval)

## Getting Started

### Prerequisites

- Node.js 20+
- pnpm 9+
- A [Google Gemini API key](https://aistudio.google.com/app/apikey)

### Installation

```bash
git clone https://github.com/bazooo83/tiktok-bot.git
cd tiktok-bot
pnpm install
```

### Environment Variables

Create a `.env` file in the root (never commit it):

```
GEMINI_API_KEY=your_gemini_api_key_here
SESSION_SECRET=any_random_string
```

### Running Locally

Start the API server:

```bash
pnpm --filter @workspace/api-server run dev
```

Start the frontend:

```bash
pnpm --filter @workspace/tiktok-bot run dev
```

The app will be available at `http://localhost:5173`.

## API Endpoints

All endpoints are under `/api/bot`.

| Method | Path | Body | Description |
|--------|------|------|-------------|
| POST | `/api/bot/reply` | `{ "comment": "..." }` | Generate a reply to a comment |
| POST | `/api/bot/caption` | `{ "idea": "..." }` | Generate a caption + hashtags |
| POST | `/api/bot/ideas` | `{ "topic": "..." }` | Generate 3 trending video ideas |

All responses return `{ "text": "..." }`.

## Project Structure

```
├── artifacts/
│   ├── api-server/       # Express API backend
│   └── tiktok-bot/       # React + Vite frontend
├── lib/
│   ├── api-spec/         # OpenAPI specification
│   ├── api-zod/          # Generated Zod schemas
│   └── api-client-react/ # Generated React Query hooks
├── python-scripts/
│   └── tiktok_bot.py     # Original Python CLI bot
└── pnpm-workspace.yaml
```

## Python CLI (original)

A standalone Python version is also included:

```bash
pip install google-genai
GEMINI_API_KEY=your_key python3 python-scripts/tiktok_bot.py
```

## License

MIT
