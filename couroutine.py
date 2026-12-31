# import asyncio


# # Define a coroutine function
# async def greet():

#     print("Hello Student")


# # Create a coroutine object
# result = greet()

# print(type(result))

# # Execute the coroutine
# asyncio.run(result)





import asyncio


# Simulate fetching data from a server
async def fetch_data():

    print("Fetching data...")

    await asyncio.sleep(3)

    return "Data received"


# Main coroutine
async def main():

    result = await fetch_data()

    print(result)


# Execute the asynchronous program
asyncio.run(main())