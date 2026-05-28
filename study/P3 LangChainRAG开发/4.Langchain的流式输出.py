from langchain_community.llms.tongyi import Tongyi

model=Tongyi(model="qwen-max",api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b")

#调用stream方法获取流式输出
response=model.stream("你是谁")

for chunk in response:
    print(chunk,end="",flush=True)