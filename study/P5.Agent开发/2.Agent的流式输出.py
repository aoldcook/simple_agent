from langchain.agents import create_agent
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.tools import tool


@tool(description="获取股价，传入股票名称，返回字符串信息")
def get_price(name):
    return f"股票{name}的价格是100元"

@tool(description="获取股票信息，传入股票名称，返回字符串信息")
def get_info(name: str) -> str:
    return f"股票{name}，是一家A股上市公司，专注于IT职业教育。"

agent=create_agent(
    model=ChatTongyi(
        model="qwen3-max",
        api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b"
    ),
    tools=[get_price,get_info],
    system_prompt="你是一个智能助手，可以回答股票相关问题，记住请告知我思考过程，让我知道你为什么调用某个工具"
)

for chunk in agent.stream(
    {
        "messages":[{"role":"user","content":"股票A的价格是多少,并介绍一下这支股票"}]   
        },
    stream_mode="values",
):
    latest_chunk=chunk["messages"][-1]
    if latest_chunk.content:
        print(type(latest_chunk).__name__,latest_chunk.content)

    try:
        if latest_chunk.tool_calls:
            print(f"工具调用： { [tc['name'] for tc in latest_chunk.tool_calls]  }")
    except AttributeError:
        pass


