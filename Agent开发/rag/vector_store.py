from hashlib import md5
from httpx import get
from langchain_community.vectorstores import LanceDB
import lancedb
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

import os
import sys

root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if root not in sys.path:
    sys.path.append(root)
from Agent开发.utils.config_handler import lancedb_conf
from Agent开发.model.factory import embed_model
from Agent开发.utils.path_tool import get_abs_path
from Agent开发.utils.logger_handler import logger
from Agent开发.utils.file_handler import pdf_loader, txt_loader, listdir_with_allowed_type, get_file_md5_hex

class VectorStoreService:
    def __init__(self) -> None:
        db=lancedb.connect(get_abs_path(lancedb_conf["lance_db_path"]))
        self.vector_store=LanceDB(connection=db,
        table_name=lancedb_conf["table_name"],
        embedding=embed_model,
        )

        self.splitter=RecursiveCharacterTextSplitter(
            chunk_size=lancedb_conf["chunk_size"],
            chunk_overlap=lancedb_conf["chunk_overlap"],
            separators=lancedb_conf["separators"],
            length_function=len,
        )

    def get_retriever(self):
        return self.vector_store.as_retriever(search_kwargs={"k": lancedb_conf["k"]})

    def load_document(self):
        """
        从数据文件夹内读取数据文件，转为向量存入向量库
        要计算文件的MD5做去重
        :return: None
        """

        def check_md5_hex(md5_for_check:str):
            if not os.path.exists(get_abs_path(lancedb_conf["md5_hex_store"])):
                open(get_abs_path(lancedb_conf["md5_hex_store"]),"w",encoding="utf-8").close()
                return False#文件不存在，直接返回False

            else:
                with open(get_abs_path(lancedb_conf["md5_hex_store"]),"r",encoding="utf-8") as f:
                    md5_hexs=f.readlines()
                    for line in md5_hexs:
                        line=line.strip()
                        if md5_for_check==line:
                            return True
                    return False#没有找到，返回False

        def save_md5_hex(md5_hex:str):
            with open(get_abs_path(lancedb_conf["md5_hex_store"]),"a",encoding="utf-8") as f:
                f.write(md5_hex+"\n")

        def get_file_documents(read_path:str):
            if read_path.endswith(".pdf"):
                return pdf_loader(get_abs_path(read_path))
            elif read_path.endswith(".txt"):
                return txt_loader(get_abs_path(read_path))
            else:
                logger.error(f"[文件读取]文件{read_path}不是pdf或txt文件")
                return []

        allowed_files_path=listdir_with_allowed_type(
            get_abs_path(lancedb_conf["data_path"]),
            lancedb_conf["allow_knowledge_file_type"],
        )

        for path in allowed_files_path:
            #获取文件的md5值
            md5_hex=get_file_md5_hex(path)
            if check_md5_hex(md5_hex):
                logger.info(f"[文件读取]文件{path}的md5值{md5_hex}已存在，跳过")
                continue

            try:
                documents:list[Document]=get_file_documents(path)
                if not documents:
                    logger.error(f"[文件读取]文件{path}读取为空，跳过")
                    continue

                split_document=self.splitter.split_documents(documents)
                if not split_document:
                    logger.error(f"[文件读取]文件{path}切分后为空，跳过")
                    continue

                #将切分后的文档存入向量库
                self.vector_store.add_documents(split_document)

                #将文件的md5值存入文件
                save_md5_hex(md5_hex)

                logger.info(f"[文件读取]文件{path}的md5值{md5_hex}已存入向量库")

            except Exception as e:
                logger.error(f"[文件读取]文件{path}存入向量库时出错：{e}")
                continue

if __name__=="__main__":
    vector_store_service=VectorStoreService()
    vector_store_service.load_document()

    retriever=vector_store_service.get_retriever()

    res = retriever.invoke("迷路")
    for r in res:
        print(r.page_content)
        print("-"*20)
