<div align="center">

# Website Builder

**Describe a shop in a chat message. Get a working React site back.**

[![CI](https://github.com/YacineMK/v-1/actions/workflows/ci.yml/badge.svg)](https://github.com/YacineMK/v-1/actions/workflows/ci.yml)
![Python 3.13](https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Postgres 16](https://img.shields.io/badge/Postgres-16-4169E1?logo=postgresql&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)

[Quick start](#quick-start) · [Build a site](#build-a-site-with-the-api) · [API](#api) · [Settings](#settings)

<img src="docs/site.gif" alt="A manga shop built by the agents: home page, products and the Arabic version" width="850">

<sub>A manga shop built by the agents, in English and Arabic. Recorded in March 2026 with an earlier version.</sub>

</div>

AI agents plan the site, design it, write the code and fix the build. You get a live preview link and the source
code, and you keep chatting to change it.

- **Web app or API:** use the app in your browser, or connect your own over HTTP.
- **Saved chats:** every message and reply is saved in Postgres.
- **One sandbox per channel:** each site is built in its own container, away from your database.
- **Live preview:** open the site in the browser while it changes.
- **Your code:** download the source as a zip at any time.

## Quick start

You need Docker with Compose, about 6 GB of free disk space and a
[Gemini API key](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/YacineMK/v-1.git && cd v-1
cp .env.example .env    # then fill in the 4 required values
docker compose up -d --build
```

The first start is slow, because it downloads the sandbox image. Then open http://localhost:7778 and say what you
want to build:

<img src="docs/web.png" alt="The web app: your sites on the left, the chat in the middle and the live preview on the right" width="850">

<sub>The web app. The shop in this picture is a sample page.</sub>

You can also try every endpoint of the API at http://localhost:7777/docs:

<img src="docs/api.png" alt="Interactive API docs listing every endpoint" width="850">

## Build a site with the API

<img src="docs/build.gif" alt="Animation: a chat message goes to the planner, designer, developer and QA, and the shop takes shape" width="850">

<sub>How a build runs. Shortened: a real build takes longer.</sub>

```bash
API=http://localhost:7777/v1
AUTH="Authorization: Bearer YOUR_API_KEY"
JSON="Content-Type: application/json"

# 1. Create a channel. One channel is one site.
curl -X POST $API/channels -H "$AUTH" -H "$JSON" -d '{"name": "Shoe shop"}'

# 2. Say what you want. The build runs in the background.
curl -X POST $API/messages -H "$AUTH" -H "$JSON" \
  -d '{"channel_id": 1, "message": "Build a modern shop for running shoes"}'

# 3. Read the chat. When the build is done, the reply has the preview link.
curl $API/channels/1/messages -H "$AUTH"

# 4. Ask for changes, or answer a question from the agents.
curl -X POST $API/messages -H "$AUTH" -H "$JSON" \
  -d '{"channel_id": 1, "message": "Make the header green"}'

# 5. Download the code.
curl $API/channels/1/download -H "$AUTH" -o site.zip
```

## How it works

```mermaid
flowchart LR
    web([Web app]) --> api[API]
    app([Your app]) --> api
    api <--> db[(Postgres)]
    db <-->|jobs and replies| worker[Worker]
    worker --> agents[AI agents]
    agents -->|write and build code| sandbox[sandboxd]
    sandbox --> preview([Preview link])
```

| Agent | Job | Runs |
|---|---|---|
| Orchestrator | Understands the request, asks questions, refuses what is not supported | Every message |
| Planner | Decides pages, sections and texts | New site, or pages change |
| Designer | Decides colors, fonts and layout | New site, or the look changes |
| Developer | Writes the code | Every build |
| QA | Runs the build and fixes what is broken | Every build |

## API

Every `/v1` endpoint needs the header `Authorization: Bearer <API_KEY>`.

| Endpoint | What it does |
|---|---|
| `POST /v1/channels` | Create a channel |
| `GET /v1/channels` | List channels |
| `GET /v1/channels/{id}` | Get a channel |
| `DELETE /v1/channels/{id}` | Hide a channel. Its chat and sandbox stay stored |
| `POST /v1/messages` | Send a message |
| `GET /v1/messages/{id}` | Get a message and its status |
| `GET /v1/channels/{id}/messages` | Read the chat, replies included |
| `GET /v1/channels/{id}/preview` | Get the preview link and its status |
| `GET /v1/channels/{id}/download` | Download the source as a zip |

| Status | Meaning |
|---|---|
| `pending` | Waiting for the worker |
| `in_progress` | The agents are working |
| `completed` | Done. The reply is a preview link, a question or a refusal |
| `failed` | The build broke or was interrupted. Send the message again |

## Settings

Set these in `.env`. Create each secret with `openssl rand -hex 32`.

The web app has no login: its server adds the `API_KEY` for you, so everyone who can open it can use it. It listens on
your own computer only.

| Name | Required | Meaning |
|---|---|---|
| `GOOGLE_API_KEY` | yes | Gemini key for the agents |
| `API_KEY` | yes | Key your clients send to this API |
| `SANDBOXD_TOKEN` | yes | Internal key between the app and sandboxd |
| `POSTGRES_PASSWORD` | yes | Database password |
| `WEB_PORT` | no | Port of the web app, `7778` by default |
| `WEB_DOMAIN` | no | Domain of the web app, `localhost` by default |
| `PREVIEW_PORT` | no | Port of the preview links, `8080` by default |
| `PREVIEW_DOMAIN` | no | Domain of the preview links, `localhost` by default |
| `SANDBOXD_DATA_DIR` | no | Where site files are stored, `/var/lib/sandboxd` by default |

<details>
<summary><b>Something does not work?</b></summary>

| What you see | What to do |
|---|---|
| Every message fails | Run `docker compose logs worker`. Often the Gemini key or a model name in `src/agents` is wrong |
| `port is already allocated` | Set another `PREVIEW_PORT`, or free port 7777 |
| The preview link does not open | Wait a few seconds: a sleeping site wakes up on the first visit |
| `Pool overlaps with other one` | Another Docker network uses the same addresses. Change the subnets in `docker-compose.yaml` |

</details>

## Develop

Needs [uv](https://docs.astral.sh/uv/). The tests need no Docker and no API key, and run on every push.

```bash
uv run pytest
```

The web app needs Node 24. It reads `API_KEY` from `.env` and talks to the API on port 7777.

```bash
cd web
npm install
npm run dev
npm test
```

```
src/
  api.py            starts the API
  worker.py         takes messages from Postgres and saves the replies
  workflow.py       runs the agents in order
  agents/           one file per agent
  config/prompts/   one prompt per agent
  tools/            what the agents can do
  infra/            Postgres and sandboxd
  server/           endpoints and API key check
web/                the web app: React, TypeScript, Tailwind, Glisse
```

Built with [Glisse](https://glisse.kelvinzhang.ca), [sandboxd](https://github.com/tastyeffectco/sandboxd), [Agno](https://github.com/agno-agi/agno),
[FastAPI](https://fastapi.tiangolo.com) and [Postgres](https://www.postgresql.org).
