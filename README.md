# Website Builder

[![CI](https://github.com/YacineMK/v-1/actions/workflows/ci.yml/badge.svg)](https://github.com/YacineMK/v-1/actions/workflows/ci.yml)

Describe a shop in a chat message and get a working React site back. AI agents plan it, design it, write the
code and fix the build. You get a live preview link and the source code, and you keep chatting to change it.

- **Chat over HTTP.** Every message and reply is saved in Postgres.
- **One sandbox per channel.** Each site is built in its own container, away from your database.
- **Live preview.** Open the site in the browser while it changes.
- **Your code.** Download the source as a zip at any time.

## How it works

```mermaid
flowchart LR
    app([Your app]) -->|messages| api[API]
    api <--> db[(Postgres)]
    db <-->|jobs and replies| worker[Worker]
    worker --> agents[AI agents]
    agents -->|write and build code| sandbox[sandboxd]
    sandbox --> preview([Preview link])
```

The worker takes the oldest waiting message and runs these agents:

| Agent | Job | Runs |
|---|---|---|
| Orchestrator | Understands the request, asks questions, refuses what is not supported | Always |
| Planner | Decides pages, sections and texts | New site, or pages change |
| Designer | Decides colors, fonts and layout | New site, or the look changes |
| Developer | Writes the code | Every build |
| QA | Runs the build and fixes what is broken | Every build |

## Quick start

You need Docker with Compose, about 6 GB of free disk space, and a
[Gemini API key](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/YacineMK/v-1.git && cd v-1
cp .env.example .env    # then fill in the values
docker compose up -d --build
curl http://localhost:7777/health
```

The first start is slow, because it downloads the sandbox image. You can try every endpoint in the browser at
http://localhost:7777/docs.

## Build a site

```bash
API=http://localhost:7777/v1
AUTH="Authorization: Bearer YOUR_API_KEY"
JSON="Content-Type: application/json"
```

**1. Create a channel.** One channel is one site.

```bash
curl -X POST $API/channels -H "$AUTH" -H "$JSON" -d '{"name": "Shoe shop"}'
```

**2. Say what you want.** The answer contains the message `id`. The build runs in the background.

```bash
curl -X POST $API/messages -H "$AUTH" -H "$JSON" \
  -d '{"channel_id": 1, "message": "Build a modern shop for running shoes, with dark mode"}'
```

```json
{
  "id": 1,
  "channel_id": 1,
  "message": "Build a modern shop for running shoes, with dark mode",
  "is_system": false,
  "status": "pending",
  "created_at": "2026-12-29T11:03:51.927129Z"
}
```

**3. Wait for the status**, then read the reply in the chat. It contains the preview link.

```bash
curl $API/messages/1 -H "$AUTH"
curl $API/channels/1/messages -H "$AUTH"
```

**4. Keep chatting** in the same channel to change the site or to answer a question from the agents.

```bash
curl -X POST $API/messages -H "$AUTH" -H "$JSON" \
  -d '{"channel_id": 1, "message": "Make the header green"}'
```

**5. Download the code.**

```bash
curl $API/channels/1/download -H "$AUTH" -o site.zip
```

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

Set these in `.env`.

| Name | Required | Meaning |
|---|---|---|
| `GOOGLE_API_KEY` | yes | Gemini key for the agents |
| `API_KEY` | yes | Key your clients send to this API |
| `SANDBOXD_TOKEN` | yes | Internal key between the app and sandboxd |
| `POSTGRES_PASSWORD` | yes | Database password |
| `PREVIEW_PORT` | no | Port of the preview links, `8080` by default |
| `PREVIEW_DOMAIN` | no | Domain of the preview links, `localhost` by default |
| `SANDBOXD_DATA_DIR` | no | Where site files are stored, `/var/lib/sandboxd` by default |

Create each secret with `openssl rand -hex 32`.

## Develop

Needs [uv](https://docs.astral.sh/uv/). The tests need no Docker and no API key.

```bash
uv run pytest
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
tests/
```

GitHub Actions runs the tests and builds the Docker image on every push.

## Problems

| What you see | What to do |
|---|---|
| Every message fails | Run `docker compose logs worker`. Often the Gemini key or a model name in `src/agents` is wrong |
| `port is already allocated` | Set another `PREVIEW_PORT`, or free port 7777 |
| The preview link does not open | Wait a few seconds: a sleeping site wakes up on the first visit |
| `Pool overlaps with other one` | Another Docker network uses the same addresses. Change the subnets in `docker-compose.yaml` |

## Before you put it online

- Everyone with the API key sees every channel. Add users first if you have more than one customer.
- `sandboxd` and `traefik` use the Docker socket, so run this on a machine of its own.
- The ports listen on localhost only. Put a reverse proxy with HTTPS in front.
- Run one worker. When a second one starts, it marks the build of the first one as failed.
- There are no database migrations. Changing a table means updating existing databases by hand.

## Built with

[sandboxd](https://github.com/tastyeffectco/sandboxd) · [Agno](https://github.com/agno-agi/agno) ·
[FastAPI](https://fastapi.tiangolo.com) · [Postgres](https://www.postgresql.org)
