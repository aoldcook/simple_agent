from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader=TextLoader(
    file_path="P3 LangChainRAG开发\data\Python基础语法.txt",
    encoding="utf-8",
)

document=loader.load()

splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,#每个chunk的最大字符数
    chunk_overlap=50,#每个chunk之间的重叠字符数
    #separators是一个字符串列表，用于指定文本的分隔符
    #默认是["\n\n","\n","。","！","？","、","，"]
    separators=["\n\n","\n","。","！","？","、","，"],
    length_function=len,#用于计算字符串的长度
)

splitted_documents=splitter.split_documents(documents=document)

for chunk in splitted_documents:
    print("="*20)
    print(chunk)
    print("="*20)