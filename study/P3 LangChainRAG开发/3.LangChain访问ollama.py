from langchain_ollama import OllamaLLM

#使用ollama大语言模型
model=Ollama(model="本地模型名称")

#调用invoke向模型提问
response=model.invoke("你是谁")

print(response)