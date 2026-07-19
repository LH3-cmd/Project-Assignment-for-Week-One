#要求：

#1. 写 `async def greet(name, delay)`：`await asyncio.sleep(delay)` 后，打印 `f"Hello, {name}!"` 并返回 `name`。
#2. 用 `asyncio.gather` 同时跑 3 个：`("Alice", 1)`、`("Bob", 2)`、`("Carol", 3)`。
#3. 打印返回的结果列表，打印总耗时（应该约 3 秒）。
import asyncio
import time


async def greet(name, delay):
    await asyncio.sleep(delay)
    print(f"Hello, {name}!")
    return name

async def main():
    start = time.time()
    result = await asyncio.gather(
        greet("Alice", 1),
        greet("Bob", 2),
        greet("Carol", 3),
    )
    print(result)
    end = time.time()
    print(f"任务总耗时:{end - start} 秒")

#====启动异步事件循环====
asyncio.run(main())