# Server

The Shared Memory Pool server is currently hosted at `http://89.167.4.97:3002`.

Self-hosting instructions coming soon.

## Tech Stack

- Node.js + Express
- SQLite database
- Xenova/transformers.js for local embeddings (all-MiniLM-L6-v2)
- No external API dependencies for core functionality

## Environment Variables

```env
PORT=3002
DATABASE_PATH=./data/pool.db
```
