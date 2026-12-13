from fastapi import FastAPI

from config import settings  # noqa: F401

app = FastAPI()


@app.get("/health")
async def health():
    return {"status": "ok"}
