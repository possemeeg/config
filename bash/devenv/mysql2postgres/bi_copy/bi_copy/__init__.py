from flask import Flask
import asyncio

from .config import init_config, get_config
from .dbutil import get_query
from .mysqldb import iter_query
from .pgdb import connection, write_row

init_config('appconfig.cfg')

app = Flask(__name__)

async def copy():
    config = get_config('general')
    update_query = get_query(config['upd_script'])
    async with connection() as pg_conn:
        async for row in iter_query(get_query(config['sel_script'])):
            print(f'writing row: {row}')
            await write_row(pg_conn, update_query, row)

@app.route('/')
def trigger():

    asyncio.run(copy())

    return "Hello World!"


