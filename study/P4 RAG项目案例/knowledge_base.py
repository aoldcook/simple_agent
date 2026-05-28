"""
知识库
"""

import os
import hashlib
import config_data as config
from langchain_community.vectorstores import LanceDB
import lancedb
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime

def check_md5(md5_str):
    if not os.path.exists(config.md5_file_path):
        return False
    else:
        with open(config.md5_file_path,"r") as f:
            lines=f.readlines()
            for line in lines:
                line=line.strip()
                if md5_str==line:
                    return True
            return False

def save_md5(md5_str):
    """将传入的md5字符串，记录到文件内保存"""
    with open(config.md5_file_path,"a") as f:
        f.write(md5_str+"\n")

def get_string_md5(input_str,encoding="utf-8"):
    # 将字符串转换为bytes字节数组
    str_bytes=input_str.encode(encoding)
    # 创建md5对象
    md5_obj=hashlib.md5()# 得到md5对象
    md5_obj.update(str_bytes)# 更新内容（传入即将要转换的字节数组）
    result=md5_obj.hexdigest()# 得到md5的十六进制字符串
    return result

class KnowledgeBaseService(object):
    def __init__(self):
        db=lancedb.connect(config.lance_db_path)
        self.lancedb=LanceDB(
            connection=db,
            table_name=config.table_name,
            embedding=DashScopeEmbeddings(dashscope_api_key=config.api_key,
                                          model="text-embedding-v4"),
        )

        self.splitter=RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,
            chunk_overlap=config.chunk_overlap,
            separators=config.separators,
            length_function=len,
        )

    def upload_by_str(self,data:str,filename):
        """将传入的字符串，进行向量化，存入向量数据库中"""
        # 先得到传入字符串的md5值
        md5_hex=get_string_md5(data)

        if check_md5(md5_hex):
            return "[跳过]内容已经存在知识库中"

        if len(data)>config.max_split_char_number:
            knowledge_chunk=self.splitter.split_text(data)
        else:
            knowledge_chunk=[data]

        metadata={
            "source":filename,
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator": "小夏",
        }

        self.lancedb.add_texts(
            texts=knowledge_chunk,
            metadatas=[metadata for _ in knowledge_chunk],
        )

        save_md5(md5_hex)
        return "[成功]内容已存入知识库"

if __name__=="__main__":
    service = KnowledgeBaseService()
    r = service.upload_by_str("周杰轮222", "testfile")
    print(r)
