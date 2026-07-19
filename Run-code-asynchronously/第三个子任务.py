'''要求（复用第三天的 AI 模型骨架，改成异步）：

1. 定义 `AIModel` 基类，`async def predict(self, input_data)` 抛 `NotImplementedError`。
2. 子类 `TextModel`：`predict` 里 `await asyncio.sleep(1)`，返回 `f"文本结果:{input_data}"`。
3. 子类 `ImageModel`：`predict` 里 `await asyncio.sleep(2)`，返回 `f"图像结果:{input_data}"`。
4. 写 `async def user_request(user, model, input_data)`：记录开始/结束时间，`await model.predict(...)`，返回 `{user, model, cost, result}`。
5. 用 `gather` 同时跑 4 个用户请求（2 个文本、2 个图像），打印每个用户耗时和总耗时。

'''

# 任务三代码
import time
import asyncio
from datetime import datetime

class AIModel:
    def __init__(self, name, model_type):
        self.name = name
        self.model_type = model_type

    async def predict(self, input_data):
        raise NotImplementedError("子类必须实现predict方法")

class TextModel(AIModel):
    async def predict(self, input_data):
        print(f"[{self.name}]正在生成文本：{input_data}")
        await asyncio.sleep(1)
        return f"文本结果：{input_data}"

class ImageModel(AIModel):
    async def predict(self, input_data):
        print(f"[{self.name}]正在识别图像：{input_data}")
        await asyncio.sleep(2)
        return f"图像结果：{input_data}"

async def user_request(user_name, model, input_data):
    start = datetime.now()
    result = await model.predict(input_data)
    end = datetime.now()
    cost = (end - start).total_seconds()

    return {
        "user": user_name,
        "model": model.name,
        "cost": cost,
        "result": result
    }

text_model = TextModel("GPT小助手", "文本生成")
image_model = ImageModel("图片识别器", "图片生成")

async def main():
    total_start = datetime.now()

    results = await asyncio.gather(
        user_request("用户1", TextModel("GPT小助手", "文本生成"), "帮我写一篇文章"),
        user_request("用户2", TextModel("deepseek废物版", "文本生成"), "写首诗"),
        user_request("用户3", ImageModel("图片识别器", "图片生成"), "cat.jpg"),
        user_request("用户4", ImageModel("猫狗图图", "图片生成"), "dog.png"),
    )

    total_end = datetime.now()
    total_cost = (total_end - total_start).total_seconds()

    print("\n=========请求明细=========")
    for record in results:
        print(f"用户: {record['user']}, 模型: {record['model']}, 耗时: {record['cost']:.2f}秒, 结果: {record['result']}")
    print(f"\n总耗时: {total_cost:.2f}秒")

asyncio.run(main())