from app.logger import LOGGER
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from app.config import config
from threading import Lock


class SingletonConnection(type):
    _instances = {}

    _lock = Lock()

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:
                    cls._instances[cls] = super(SingletonConnection, cls).__call__(*args, **kwargs)
        return cls._instances[cls]

class DatabaseConnection(metaclass=SingletonConnection):

    _engine = None
    _async_sessionmaker = None

    def __init__(self, db_url: str):
        user = config.DATABASE_USER
        password = config.DATABASE_PASSWORD
        host = config.DATABASE_HOST
        port = config.DATABASE_PORT
        database = config.DATABASE_NAME
        url = f"postgresql+asyncpg://{user}:{password}@{host}:{port}/{database}"
    
        if DatabaseConnection._engine is None:
            DatabaseConnection._engine = create_async_engine(url)

        if DatabaseConnection._async_sessionmaker is None:
            DatabaseConnection._async_sessionmaker = async_sessionmaker(
                DatabaseConnection._engine,
                class_=AsyncSession,
                expire_on_commit=False
            )

    @classmethod
    def get_engine(cls):
        return cls._engine

    @classmethod
    def get_async_sessionmaker(cls):
        return cls._async_sessionmaker

    async def execute_query(self, query: str, async_sessions: async_sessionmaker):
        async with async_sessions() as session:
            result = await session.execute(text(query))
            rows = result.fetchall()
            LOGGER.info("Query executed successfully")
            await session.close()
            return rows

    async def close_connection(self):
        await self._engine.dispose()

database_controller = DatabaseConnection()