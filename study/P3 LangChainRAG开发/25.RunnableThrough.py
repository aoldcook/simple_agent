from langchain_community.chat_models import ChatTongyi
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.vectorstores import InMemoryVectorStore
from langchain_core.messages import content
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

model=ChatTongyi(
    dashscope_api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b",
    model_name="qwen3-max",
)

str_parser=StrOutputParser()

chat_template=ChatPromptTemplate.from_messages([
    ("system","以我提供的资料为主，简洁和专业的回答用户问题，参考资料如下：{context}"),
    ("human","{input}"),
])

vec_store=InMemoryVectorStore(embedding=DashScopeEmbeddings(dashscope_api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b"))

vec_store.add_texts(texts=["减肥就是要少吃多练","在减脂期间吃东西要控油","跑步是很好的运动"])

input_text="怎么减肥"

#as retriever方法可以返回一个Runnable接口的子类对象
retriever=vec_store.as_retriever(search_kwargs={"k":2})

def format_func(docs):
    if not docs:
        return "没有相关资料"
    formatted_docs="["
    for doc in docs:
        formatted_docs+=doc.page_content
    formatted_docs+="]"
    return formatted_docs

chain=(
    {"input":RunnablePassthrough(),"context":retriever|format_func}|chat_template|model|str_parser
)

for chunk in chain.stream(input_text):
    print(chunk,end="",flush=True)
