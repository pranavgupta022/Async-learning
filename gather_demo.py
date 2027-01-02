import asyncio
import time


# Simulate an AI API call
async def call_ai(name, delay):

    print(f"{name} started")

    # Simulate waiting for an API response
    await asyncio.sleep(delay)

    print(f"{name} completed")

    return f"Response from {name}"


# Main asynchronous function
async def main():

    start = time.perf_counter()

    # Execute all three coroutines concurrently
    results = await asyncio.gather(
        call_ai("OpenAI", 3),
        call_ai("Gemini", 2),
        call_ai("Claude", 5)
    )

    print("Results:", results)

    end = time.perf_counter()

    print(f"Total time: {end - start:.2f} seconds")


# Start the event loop
asyncio.run(main())