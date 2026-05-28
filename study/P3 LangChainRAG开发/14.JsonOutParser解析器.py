from langchain_community.chat_models import ChatTongyi
from langchain_core.output_parsers import JsonOutputParser,StrOutputParser
from langchain_core.prompts import PromptTemplate

model=ChatTongyi(model="qwen3-max",api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b")

str_parser=StrOutputParser()
json_parser=JsonOutputParser()

first_template=PromptTemplate.from_template(
    "我的邻居姓{last_name}，他今天刚生了一个{gender}，请给孩子起一个名字，只回答名字即可,并将结果封装在一个json中,json的key为name，value为孩子的名字。"
)

second_template=PromptTemplate.from_template(
    "请分析{name}这个姓名的含义。"
)

chain=first_template|model|json_parser|second_template|model|str_parser

res=chain.invoke(input={"last_name":"夏","gender":"女孩"})

print(res)
print(type(res))