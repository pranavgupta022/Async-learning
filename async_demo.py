
import asyncio
import time


# Define an asynchronous function
async def call_api(name):

    print(f"{name} started")

    # Simulate waiting for an API response
    await asyncio.sleep(3)

    print(f"{name} completed")


# Main asynchronous function
async def main():

    start = time.perf_counter()

    # Execute all three coroutines concurrently
    await asyncio.gather(
        call_api("OpenAI"),
        call_api("Gemini"),
        call_api("Claude")
    )

    end = time.perf_counter()

    print(f"Total time: {end - start:.2f} seconds")


# Start the asyncio event loop
asyncio.run(main())