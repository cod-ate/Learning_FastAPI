import asyncio

# asynchronous program
# async keyword makes the function asynchronous
async def task1():
    print("Task 1 started")

    # here await keyword allows other parts of the program to run normally while this particular function
    # is under sleep mode 
    await asyncio.sleep(2)

    print("Task 1 completed")


asyncio.run(task1())