"""
提供chain中的retriever
"""
import config_data as config
from langchain_community.vectorstores.lancedb import LanceDB
import lancedb
from langchain_community.embeddings import DashScopeEmbeddings

class VectorStoreService(object):
    def __init__(self,embedding) -> None:
        """
        :param embedding: 嵌入模型的传入
        """
        db=lancedb.connect(config.lance_db_path)
        self.vector_store=LanceDB(
            connection=db,
            table_name=config.table_name,
            embedding=embedding,
        )

    def get_retriever(self):
        return self.vector_store.as_retriever(
            search_kwargs={"k": config.search_k},
        )


if __name__ == '__main__':
    retriever = VectorStoreService(DashScopeEmbeddings(model="text-embedding-v4",
                                                       dashscope_api_key=config.api_key)).get_retriever()

    res = retriever.invoke("我的体重180斤，尺码推荐")
    print(res)