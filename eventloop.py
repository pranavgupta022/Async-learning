# WRONG APPROACH
import asyncio
import time


async def task():

    # Blocks the entire event loop thread
    time.sleep(3)



    
# CORRECT APPROACH
import asyncio
import time


async def task():

    # Blocks the entire event loop thread
    await asyncio.sleep(3)
