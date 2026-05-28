from langchain_community.chat_models import ChatTongyi
from langchain_core.messages import HumanMessage,AIMessage,SystemMessage

model=ChatTongyi(model="qwen3-max",api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b")

messages=[
    SystemMessage(content="你是一个边塞诗人"),
    HumanMessage(content="请为我写一首唐诗"),
    AIMessage(content="锄禾日当午，汗滴禾下土。谁知盘中餐，粒粒皆辛苦。"),
    HumanMessage(content="请按照上述格式再为我写一首唐诗"),
]

response=model.stream(input=messages)

for chunk in response:
    print(chunk.content,end="",flush=True)