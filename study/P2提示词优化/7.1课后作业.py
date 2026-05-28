from openai import OpenAI
import json

example_data=[{"content":"2025年第100期，开号红球22 21 06 01 03 11 蓝球 07，一等奖中奖为2注。",
               "answers":{"期数":"2025年第100期","中奖号码":"22 21 06 01 03 11","一等奖":"2注"}},
            {"content":"2025101期，有3住1等奖，10注2等奖，开号蓝球11，中奖红球3 5 11 12 16。",
             "answers":{"期数":"2025101期","中奖号码":"3 5 11 12 16","一等奖":"3注"}}]

schema=["期数","中奖号码","一等奖"]

question="2025年第102期，开号红球24 21 08 01 03 11 蓝球 07，一等奖中奖为1注。"

client=OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b"   
)

messages=[{"role":"system","content":f"你帮我完成信息抽取，我给你句子，你抽取{schema}信息，按JSON字符串输出，如果某些信息不存在，用'原文未提及'表示，请参考如下示例："}]

for example in example_data:
    messages.append({"role":"user","content":example["content"]})
    messages.append({"role":"system","content":json.dumps(example["answers"],ensure_ascii=False)})

response=client.chat.completions.create(
    model="qwen3-max",
    messages=messages+[{"role":"user","content":f"按照示例，提取下面这段文本中的信息{question}"}]
)

print(response.choices[0].message.content)