import time

# Simulate an API call taking 3 seconds
def call_api(name):

    print(f"{name} started")

    time.sleep(3)

    print(f"{name} completed")


# Record starting time
start = time.perf_counter()

# Execute API calls one by one
call_api("OpenAI")
call_api("Gemini")
call_api("Claude")

# Calculate total execution time
end = time.perf_counter()

print(f"Total time: {end - start:.2f} seconds")