import aiomysql
from contextlib import asynccontextmanager, AsyncExitStack

from .config import get_config

@asynccontextmanager
async def get_pool():
    config = get_config('mysqldb')
    pool = await aiomysql.create_pool(
            host = config['host'],
            user = config['user'],
            password = config['password'],
            port = int(config['port']),
            db = config['database'])
    try:
        yield pool
    finally:
        pool.close()

@asynccontextmanager
async def cursor(pool):
    async with pool.acquire() as conn:
        #async with conn.cursor(aiomysql.DictCursor) as cur:
        async with conn.cursor() as cur:
            yield cur

async def iter_query(script):
    async with AsyncExitStack() as exit_stack:
        pool = await exit_stack.enter_async_context(get_pool())
        cur = await exit_stack.enter_async_context(cursor(pool))

        await cur.execute(script)

        for row in await cur.fetchall():
            yield row
