from langchain_community.embeddings import DashScopeEmbeddings

embeddings=DashScopeEmbeddings(dashscope_api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b")

print(embeddings.embed_query("你好"))
print(embeddings.embed_documents(["你好","我好"]))