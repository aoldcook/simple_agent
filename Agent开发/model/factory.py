from abc import ABC, abstractmethod
from typing import Optional
from langchain_core.embeddings import Embeddings
from langchain_community.chat_models.tongyi import BaseChatModel
from langchain_community.chat_models import ChatTongyi
from langchain_community.embeddings import DashScopeEmbeddings
try:
    from ..utils.config_handler import rag_conf
except ImportError:
    import os
    import sys

    project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    if project_root not in sys.path:
        sys.path.append(project_root)
    from Agent开发.utils.config_handler import rag_conf

class BaseModelFactory(ABC):
    @abstractmethod
    def generator(self)->Optional[Embeddings|BaseChatModel]:
        pass

class ChatModelFactory(BaseModelFactory):
    def generator(self)->Optional[BaseChatModel]:
        model=ChatTongyi(model=rag_conf["chat_model_name"],api_key=rag_conf["api_key"])
        return model

class EmbeddingModelFactory(BaseModelFactory):
    def generator(self)->Optional[Embeddings]:
        model=DashScopeEmbeddings(model=rag_conf["embedding_model_name"],dashscope_api_key=rag_conf["api_key"])
        return model

chat_model=ChatModelFactory().generator()
embed_model=EmbeddingModelFactory().generator()

