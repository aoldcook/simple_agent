from langchain_core.vectorstores import InMemoryVectorStore
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.document_loaders import CSVLoader

loader=CSVLoader(
    file_path="P3 LangChainRAG开发\data\info.csv",
    encoding="utf-8",#指定文件编码为utf-8
    source_column="source",#指定本条数据来源是哪一列
)

doc=loader.load()

#id1,id2,id3...
#向量存储的增删改查

vec_store=InMemoryVectorStore(embedding=DashScopeEmbeddings(dashscope_api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b"))
vec_store.add_documents(documents=doc,#被添加的文件，类型为list[Document]
ids=["id"+str(i) for i in range(1,len(doc)+1)],#指定每个文档的id
)

vec_store.delete(ids=["id1","id2"])

result=vec_store.similarity_search(query="Python语言学起来简单吗？",k=3)#k表示返回多少个最相似的文档

print(result)
