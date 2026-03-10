from fastapi import FastAPI
import httpx

app = FastAPI()

servers = [
    "http://localhost:8001",
    "http://localhost:8002",
    "http://localhost:8003"
]

current = 0


@app.get("/")
async def route_request():
    global current

    server = servers[current]
    current = (current + 1) % len(servers)

    async with httpx.AsyncClient() as client:
        response = await client.get(server)

    return response.json()