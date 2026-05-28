"""
总结服务类：用户提问，搜索参考资料，将提问和参考资料提交给模型，让模型总结回复
"""

from re import S
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
try:
    from .vector_store import VectorStoreService
except ImportError:
    from vector_store import VectorStoreService
from langchain_core.prompts import PromptTemplate

import os
import sys
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if root not in sys.path:
    sys.path.append(root)
from Agent开发.model.factory import chat_model
from Agent开发.utils.prompt_loader import load_rag_prompts


class RagSummarizeService(object):
    def __init__(self) -> None:
        self.vector_store=VectorStoreService()
        self.retriever=self.vector_store.get_retriever()
        self.prompt_text=load_rag_prompts()
        self.prompt_template=PromptTemplate.from_template(self.prompt_text)
        self.model=chat_model
        self.chain=self._init_chain()
    
    def _init_chain(self):
        chain=self.prompt_template|self.model|StrOutputParser()
        return chain

    def retriever_docs(self, query: str) -> list[Document]:
        return self.retriever.invoke(query)

    def rag_summarize(self, query: str) -> str:
        docs=self.retriever_docs(query)

        context=""
        counter=0

        for doc in docs:
            context += f"【参考资料{counter}】: 参考资料：{doc.page_content} | 参考元数据：{doc.metadata}\n"
            counter+=1
            
        return self.chain.invoke({
            "context":context,
            "input":query,
        })

if __name__ == '__main__':
    rag = RagSummarizeService()

    print(rag.rag_summarize("小户型适合哪些扫地机器人"))
