from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool
from langchain.agents import create_agent

@tool
def get_current_time():
    """获取当前时间"""
    return "2023-12-12 12:00:00"

agent=create_agent(
    model=ChatTongyi(
        model="qwen3-max",
        api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b"
    ),
    tools=[get_current_time],
    system_prompt="你是一个专业的助手，你需要根据用户的问题，使用工具来回答用户的问题。"
)

res=agent.invoke(
    {
        "messages":[
            {"role":"user","content":"当前时间是？"}
        ]
    }
)

for msg in res["messages"]:
    print(type(msg).__name__,msg.content)