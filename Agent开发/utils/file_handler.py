import os
import hashlib
from langchain_core.documents import Document
try:
    from .path_tool import get_abs_path
except ImportError:
    from path_tool import get_abs_path
try:
    from .logger_handler import logger
except ImportError:
    from logger_handler import logger
try:
    from .config_handler import prompts_conf
except ImportError:
    from config_handler import prompts_conf
from langchain_community.document_loaders import PyPDFLoader,TextLoader


def get_file_md5_hex(file_path:str):
    if not os.path.exists(get_abs_path(file_path)):
        logger.error(f"[md5计算]文件{file_path}不存在")
        return None

    if not os.path.isfile(get_abs_path(file_path)):
        logger.error(f"[md5计算]文件{file_path}不是普通文件")
        return None

    chunk_size=4096
    md5_obj=hashlib.md5()
    try:
        with open(get_abs_path(file_path),"rb") as f:
            while chunk:=f.read(chunk_size):
                md5_obj.update(chunk)
            """
            chunk = f.read(chunk_size)
            while chunk:
                
                md5_obj.update(chunk)
                chunk = f.read(chunk_size)
            """
            md5_hex=md5_obj.hexdigest()
            return md5_hex
    except Exception as e:
        logger.error(f"[md5计算]文件{file_path}计算md5时出错：{e}")
        return None

def listdir_with_allowed_type(path:str,allowed_types:tuple[str]|list[str]):
    files=[]
    allowed_types=tuple(allowed_types)

    if not os.path.isdir(get_abs_path(path)):
        logger.error(f"[文件遍历]路径{path}不是目录")
        return files
    
    for f in os.listdir(get_abs_path(path)):
        if f.endswith(allowed_types):
            files.append(os.path.join(path,f))
    return tuple(files)

def pdf_loader(file_path:str,password=None)->list[Document]:
    loader=PyPDFLoader(get_abs_path(file_path),password=password)
    return loader.load()

def txt_loader(file_path:str)->list[Document]:
    loader=TextLoader(get_abs_path(file_path),encoding="utf-8")
    return loader.load()
