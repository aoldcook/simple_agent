from langchain_core.prompts import PromptTemplate
from langchain_community.llms.tongyi import Tongyi

model=Tongyi(model="qwen-max",api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b")

prompt_template=PromptTemplate.from_template(
    "我的邻居姓{lastname}，他最近刚生了一个{gender}，请给他的孩子起一个名字,简单回答"
)

prompt_text=prompt_template.format(lastname="王",gender="男")

res=model.invoke(input=prompt_text)
print(res)