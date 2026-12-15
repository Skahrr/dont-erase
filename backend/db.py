from sqlalchemy.ext.asyncio import create_async_engine

from config import settings

engine = create_async_engine(settings.postgres_url)


async def get_db():
    async with engine.connect() as conn:
        yield conn
