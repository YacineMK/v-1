# Website Builder Module API

AI-powered website builder API that automatically creates, designs, develops, tests, and deploys web projects through autonomous agents.

## how to run
```bash
python src/worker.py
python src/api.py 
```

## API Overview

The API runs on **port 7777** and provides endpoints to create channels (projects) and submit build requests via messages.

## Quick Start

### 1. Create a Channel (Project)

A channel is a container for your project. Create one with:

```bash
curl -X POST "http://localhost:7777/v1/channels" \
  -H "Content-Type: application/json" \
  -d '{"name": "My Project Name"}'
```


Save the `channel_id` for the next step.

### 2. Submit a Build Request

Send a detailed prompt to the channel to start building:

```bash
curl -X POST "http://127.0.0.1:7777/v1/messages" \
  -H "Content-Type: application/json" \
  -d '{
    "channel_id": id,
    "message": "Create a modern e-commerce store with product filtering, shopping cart, and checkout"
  }'
```



## API Endpoints

### Channels

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/v1/channels` | `POST` | Create a new channel/project |
| `/v1/channels` | `GET` | List all channels |
| `/v1/channels/{id}` | `GET` | Get channel details |

### Messages

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/v1/messages` | `POST` | Submit a build request |
| `/v1/messages/{id}` | `GET` | Get message/build status |
| `/v1/channels/{id}/messages` | `GET` | List all messages in a channel |

## What the API Does

1. **Planner Agent** → Analyzes requirements and creates architecture
2. **Designer Agent** → Designs UI/UX with brand guidelines and components
3. **Developer Agent** → Generates production-ready React code
4. **QA Agent** → Runs tests, finds bugs, fixes them automatically

## Request Format

### Create Channel

```json
{
  "name": "string (required)",
  "description": "string (optional)"
}
```

### Submit Build Request

```json
{
  "channel_id": "integer (required)",
  "message": "string (detailed project description)"
}
```

**Message Guidelines:**
- Be specific about design style and brand identity
- List all required features and pages
- Specify color palette and typography preferences
- Mention target audience and use cases
- Include any third-party API integrations needed

## Response Status

| Status | Meaning |
|--------|---------|
| `pending` | Build request queued |
| `in_progress` | Agents are actively building |
| `completed` | Build finished successfully |
| `failed` | Build failed (check error logs) |

## Example: E-Commerce Store

```bash
curl -X POST "http://127.0.0.1:7777/v1/messages" \
  -H "Content-Type: application/json" \
  -d '{
    "channel_id": 1,
    "message": "Create an e-commerce store with: product catalog with images, search/filter by category, shopping cart with quantity adjustment, user authentication, order history, admin dashboard for managing products and orders. Design: modern minimalist style with dark mode support. Colors: primary blue (#007AFF), dark gray (#1A1A1A). Mobile-responsive using shadcn/ui components."
  }'
```
