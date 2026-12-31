
# import asyncio
# import time


# # Simulate a slow API call
# async def task(name):
#     print(f"{name} started")
#     await asyncio.sleep(3)
#     print(f"{name} completed")

# async def main():

#     start = time.perf_counter()

#     # Execute coroutines sequentially
#     await task("Task A")
#     await task("Task B")
#     await task("Task C")

#     end = time.perf_counter()

#     print(f"Total time: {end - start:.2f} seconds")


# asyncio.run(main())







import asyncio
import time


# Simulate API calls with different delays
async def call_api(name, delay):

    print(f"{name} started")

    await asyncio.sleep(delay)

    print(f"{name} completed")

    return f"Response from {name}"

async def main():

    start = time.perf_counter()

    # Schedule multiple coroutines concurrently
    results = await asyncio.gather(
        call_api("OpenAI", 3),
        call_api("Gemini", 2),
        call_api("Claude", 5)
    )

    print("\nResults:", results)

    end = time.perf_counter()

    print(f"Total time: {end - start:.2f} seconds")


asyncio.run(main())

