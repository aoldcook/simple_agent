from langchain_community.chat_models import ChatTongyi
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda

model=ChatTongyi(model="qwen3-max",api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b")

#函数入参是AIMessage，返回值是一个字典，字典的key为name，value为AIMessage的content
my_func=RunnableLambda(lambda ai_msg:{"name":ai_msg.content})

str_parser=StrOutputParser()

first_template=PromptTemplate.from_template(
    "我的邻居姓{last_name}，他今天刚生了一个{gender}，请给孩子起一个名字，只回答名字即可。"
)

second_template=PromptTemplate.from_template(
    "请分析{name}这个姓名的含义。"
)

chain=first_template|model|my_func|second_template|model|str_parser
#Runnable类对象可以直接入链

for chunk in chain.stream(input={"last_name":"夏","gender":"女孩"}):
    print(chunk,end="",flush=True)
