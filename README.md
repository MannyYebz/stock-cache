# Stock Price Cache with Redis & Docker

A Python project that demonstrates the **cache-aside pattern** using Redis and Docker. Instead of hitting the Yahoo Finance API on every request, stock prices are cached in Redis for 30 seconds — reducing latency and unnecessary API calls.

## How It Works

1. Script checks Redis for the requested stock ticker
2. **Cache hit** → returns the cached price instantly
3. **Cache miss** → fetches from Yahoo Finance, stores in Redis with a 30-second expiry, then returns it

## Tech Stack

- Python
- Redis (Docker-hosted)
- `yfinance` — fetches real-time stock data
- `redis-py` — Python client for Redis
- `uv` — dependency and environment management

## Prerequisites

- Docker installed and running
- Python 3.x
- `uv` installed

## Setup & Usage

**1. Start the Redis container**
```bash
docker run --name my-redis -d -p 6379:6379 redis
```

**2. Install dependencies**
```bash
uv add redis yfinance
```

**3. Run the script**
```bash
python main.py
```

## Example Output