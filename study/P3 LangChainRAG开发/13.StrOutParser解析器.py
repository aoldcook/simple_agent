from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models import ChatTongyi

model=ChatTongyi(model="qwen3-max",api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b")

prompt_template=PromptTemplate.from_template(
    "我的邻居姓{last_name}，他今天刚生了一个{gender}，请给孩子起一个名字，只回答名字即可。"
)

parser=StrOutputParser()

chain=prompt_template|model|parser|model|parser

res=chain.invoke(input={"last_name":"王","gender":"男孩"})

print(res)
