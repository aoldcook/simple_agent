import os
from openai import OpenAI

client=OpenAI(
    api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

completion=client.chat.completions.create(
    model="qwen3-max",
    messages=[
        {"role":"system","content":"你是一个有用的帮手"},
        {"role":"user","content":"你是谁，你能做什么?"}
    ],
    stream=True
)

for chunk in completion:
    print(chunk.choices[0].delta.content,end='',flush=True)