# import time

# print("Task started")

# time.sleep(5)

# print("Task completed")




import asyncio

async def main():

    print("Task started")

    await asyncio.sleep(5)

    print("Task completed")


asyncio.run(main())