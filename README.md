# Website Builder

An API that builds websites with AI agents. You chat in a channel, the agents build a React site for it, and you
get a preview link and the source code. Chats are saved in Postgres.

```
your app ──> api ──> Postgres <── worker ──> planner, designer, developer, QA
                                    └──────> sandboxd (one sandbox per channel) ──> preview link
```

## Run

Needs Docker with Compose, and a Gemini API key.

```bash
cp .env.example .env   # fill in the values
docker compose up -d --build
```

The first start downloads the sandbox image (about 5 GB). The API runs on http://localhost:7777 and its
interactive docs are on http://localhost:7777/docs.

## Use

```bash
API=http://localhost:7777/v1
AUTH="Authorization: Bearer <API_KEY from .env>"
JSON="Content-Type: application/json"

curl -X POST $API/channels -H "$AUTH" -H "$JSON" -d '{"name": "Shoe shop"}'
curl -X POST $API/messages -H "$AUTH" -H "$JSON" -d '{"channel_id": 1, "message": "Build a modern shop for running shoes"}'
curl $API/channels/1/messages -H "$AUTH"
curl $API/channels/1/preview -H "$AUTH"
curl $API/channels/1/download -H "$AUTH" -o site.zip
```

To change the site or answer a question from the agents, send another message to the same channel.

| Endpoint | What it does |
|---|---|
| `POST /v1/channels` | Create a channel |
| `GET /v1/channels` | List channels |
| `GET /v1/channels/{id}` | Get a channel |
| `DELETE /v1/channels/{id}` | Hide a channel. Its chat and sandbox stay stored |
| `POST /v1/messages` | Send a message |
| `GET /v1/messages/{id}` | Get a message and its status |
| `GET /v1/channels/{id}/messages` | Read the chat, replies included |
| `GET /v1/channels/{id}/preview` | Get the preview link |
| `GET /v1/channels/{id}/download` | Download the source as a zip |

A message is `pending`, then `in_progress`, then `completed` or `failed`. Replies have `is_system: true`.

## Develop

```bash
uv run pytest
docker compose logs -f worker
```

## Before you put it online

- Everyone with the API key sees every channel. Add users first if you have more than one customer.
- `sandboxd` and `traefik` use the Docker socket, so run this on a machine of its own.
- Ports listen on localhost only. Put a reverse proxy with HTTPS in front.
- Run one worker. A second one would mark the first one's build as failed when it starts.
