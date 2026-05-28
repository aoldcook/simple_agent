from openai import OpenAI

client=OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b"   
)

reponse=client.chat.completions.create(
    model="qwen3-max",
    messages=[
        {"role":"system","content":"你是一个有用的AI助手，不说废话，只回答问题"},
        {"role":"assistant","content":"好的，我会尽力回答你的问题。"},
        {"role":"user","content":"小明有三个苹果"},
        {"role":"assistant","content":"好的，小明有三个苹果。"},
        {"role":"user","content":"小红给了小明三个香蕉"},
        {"role":"assistant","content":"好的。"},
        {"role":"user","content":"现在有几个水果？"},
    ],
    stream=True
)

for chunk in reponse:
    print(chunk.choices[0].delta.content,
    end=" ",#每一段之间用空格隔开
    flush=True #立刻刷新缓冲区
    )