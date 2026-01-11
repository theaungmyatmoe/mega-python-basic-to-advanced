# Sync vs. Async
import asyncio
import time


def make_coffee(id: int):
    print(f"Start Making Coffee {id}")
    time.sleep(1)  # Blocking
    print(f"End Making Coffee {id}")


def main_sync():
    start_time = time.perf_counter()
    make_coffee(1)
    make_coffee(2)
    make_coffee(3)
    end_time = time.perf_counter()
    print(f"Time taken: {end_time - start_time:.2f} seconds")
    # Sync -> Task 1 by 1 => 1 + 1 + 1 = 3s




# Task
async def make_coffee_async(id:int):
    print(f"Start Making Coffee {id}")
    await asyncio.sleep(1) # Non Blocking
    print(f"End Making Coffee {id}")

async def main_async():
    start_time = time.perf_counter()
    await asyncio.gather(make_coffee_async(1), make_coffee_async(2), make_coffee_async(3)) # Non Blocking
    end_time = time.perf_counter()
    print(f"Time taken: {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    main_sync()

    asyncio.run(main_async())




