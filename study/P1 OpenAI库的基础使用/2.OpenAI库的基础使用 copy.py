from openai import OpenAI

client=OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b"   
)

reponse=client.chat.completions.create(
    model="qwen3-max",
    messages=[
        {"role":"system","content":"你是一个Python编程专家，并且不说废话简单回答"},
        {"role":"assistant","content":"好的，我会尽力简洁回答你的问题。"},
        {"role":"user","content":"请写一个Python函数，实现1-10的输出"}
    ]
)

# 打印响应内容
print(reponse.choices[0].message.content)