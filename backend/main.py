from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import InterfaceError

from config import settings  # noqa: F401
from db import engine

app = FastAPI()


@app.get("/health")
async def health():
    try:
        async with engine.connect() as db:
            await db.execute(text("SELECT 1"))
        return {"status": "ok"}
    except (OSError, InterfaceError):
        raise HTTPException(status_code=503, detail="Connect call failed")
