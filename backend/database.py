from sqlmodel import create_engine, Session
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine
from core.config import settings

# Use the DATABASE_URL from settings
connection_string = str(settings.DATABASE_URL).replace(
    "postgresql", "postgresql+psycopg2"
)

engine = create_engine(
    connection_string,
    echo=False  # Set to True for SQL debugging
)

# Async engine for async operations
async_connection_string = str(settings.DATABASE_URL).replace(
    "postgresql", "postgresql+asyncpg"
)
async_engine = create_async_engine(async_connection_string)

def get_session():
    with Session(engine) as session:
        yield session

async def get_async_session():
    async with AsyncSession(async_engine) as session:
        yield session