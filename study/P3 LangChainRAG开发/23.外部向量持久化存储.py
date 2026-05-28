import os
from langchain_community.vectorstores import LanceDB
import lancedb
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.document_loaders import CSVLoader

loader=CSVLoader(
    file_path=os.path.join("P3 LangChainRAG开发","data","info.csv"),
    encoding="utf-8",
    source_column="source",
)

doc=loader.load()
db=lancedb.connect("./lancedb")
emb=DashScopeEmbeddings(dashscope_api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b")

vec_store=LanceDB(connection=db,embedding=emb,table_name="test")
texts=[d.page_content for d in doc]
metadatas=[d.metadata for d in doc]
ids=[f"id{i}" for i in range(1,len(doc)+1)]
vec_store.add_documents(documents=doc,ids=ids)
res=vec_store.similarity_search("Python语言学起来简单吗？",k=3)
print(res)
