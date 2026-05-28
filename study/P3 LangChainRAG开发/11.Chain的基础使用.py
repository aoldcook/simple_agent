from langchain_community.chat_models import ChatTongyi
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder

model=ChatTongyi(model="qwen3-max",api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b")

chat_prompt=ChatPromptTemplate.from_messages(
    [
        ("system","你是一个边塞诗人"),
        MessagesPlaceholder("history"),
        ("human","请为我再写一首诗"),
    ]
)

history_data=[
    ("human","请为我写一首唐诗"),
    ("ai","锄禾日当午，汗滴禾下土。谁知盘中餐，粒粒皆辛苦。"),
    ("human","好诗，再来一首"),
    ("ai","床前明月光，疑是地上霜，举头望明月，低头思故乡。")
]

chain=chat_prompt|model

for chunk in chain.stream(input={"history":history_data}):
    print(chunk.content,end="",flush=True)