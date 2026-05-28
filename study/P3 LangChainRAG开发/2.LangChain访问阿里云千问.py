from langchain_community.llms.tongyi import Tongyi

#使用qwen-max大语言模型
model=Tongyi(model="qwen-max",api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b")

#调用invoke向模型提问
response=model.invoke("你是谁")

print(response)