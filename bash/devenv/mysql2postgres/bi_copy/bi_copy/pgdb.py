import asyncpg

from contextlib import asynccontextmanager, AsyncExitStack

from .config import get_config

@asynccontextmanager
async def connection():
    config = get_config('pgdb')
    async with asyncpg.create_pool(
            host=config['host'],
            user=config['user'],
            password=config['password'],
            database=config['database'],
            port=config['port']) as pool:
        async with pool.acquire() as conn:
            yield conn

async def write_row(conn, query, row):
    await conn.execute(query, *row)
