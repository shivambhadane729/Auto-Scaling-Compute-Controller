from fastapi import FastAPI
import socket

app = FastAPI()

hostname = socket.gethostname()

@app.get("/")
def home():
    return {"message": f"Hello from server {hostname}"}

@app.get("/health")
def health():
    return {"status": "running"}