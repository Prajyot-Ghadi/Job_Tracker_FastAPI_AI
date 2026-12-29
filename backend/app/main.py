from fastapi import FastAPI, Depends
from app.core.config import settings

from datetime import datetime
from typing import Annotated

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text


from app.db.session import get_db

app = FastAPI(title=settings.app_name)


async def get_time():
    return datetime.now().strftime("%H:%M:%S")


@app.get("/")
async def home():  # async means can receive multiple request
    return {"Message": "Welcome to the Job Tracker API"}


@app.get("/health")
async def health(db: Annotated[AsyncSession, Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "ok"}


@app.get("/about")
async def about():
    return {"app": "Job Tracker", "version": "1.0"}


@app.get("/time")
async def show_time(now: Annotated[str, Depends(get_time)]):
    # Get the current time as text like 14:35:20

    return {"time": now}


@app.get("/greeting")
async def greeting(now: Annotated[str, Depends(get_time)]):
    # The same line copied again

    return {"Message": f"hello it is {now}"}
