'''要求：

1. 写一个"模拟推理"的活：等 1 秒，返回结果。
2. 分别用**串行**（一个一个来）、**多线程**、**异步**三种方式跑 5 个活。
3. 用 `datetime` 记录每种方式的总耗时，打印出来对比。

'''
import threading
from datetime import datetime, timedelta
import asyncio
import time



#模拟推理函数
def think():
    print(f"思考开始")
    time.sleep(1)
    return f"思考完成"

#1===串行模式===  也就是一个接一个来
start = datetime.now()
for i in range(5):
    result = think()
    print(result)
    end = datetime.now()
print(f"串行模式消耗总时间:{end - start}")

#2===多线程模式=== 同时跑多个
def think_xianchengzhuanxian(thread_num):
    print(f"线程思考开始 第{thread_num}线程开始")
    time.sleep(1)
    print(f"线程思考结束 第{thread_num}线程结束")
    return f"第{thread_num}线程思考完成"

threads = []
for i in range(5):
    thread = threading.Thread(target = think_xianchengzhuanxian, args=(i,))
    threads.append(thread)
 
start = datetime.now()

for i in threads:
    i.start()
for i in threads:
    i.join()

end = datetime.now()
print(f"多线程模式消耗总时间:{end - start}")

#3===异步模式=== 算是轮流来
async def think():
    print(f"思考开始")
    await asyncio.sleep(1)
    return f"思考完成"

async def main():
    
    for i in range(5):
        start = datetime.now()
        result = await think() #think必须是异步函数才可以用await
        print(result)
        end = datetime.now()
    print(f"异步状态下消耗总时间:{end - start}")

asyncio.run(main())