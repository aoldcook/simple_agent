from sqlalchemy.orm import session
import streamlit as st
from knowledge_base import KnowledgeBaseService
import time

#添加网页标题
st.title("知识库更新服务")

#file_uploader
up_loader_file=st.file_uploader(
    label="请上传TXT文件",
    type=["txt"],
    accept_multiple_files=False,#是否接受多个文件上传
)

service = KnowledgeBaseService()
#session_state是streamlit的一个状态管理对象,就是一个字典
#可以在不同的回调函数之间共享数据
if "service" not in st.session_state:
    st.session_state["service"]=KnowledgeBaseService()


if up_loader_file is not None:
    file_name=up_loader_file.name
    file_type=up_loader_file.type
    file_size=up_loader_file.size/1024

    st.subheader(f"文件名：{file_name}")
    st.subheader(f"文件类型：{file_type}")
    st.subheader(f"文件大小：{file_size:.2f}KB")

    #get_value()函数可以获取上传文件的内容
    #get_value->byte->decode("utf-8")->str
    file_content=up_loader_file.getvalue().decode("utf-8")

    with st.spinner("载入知识库中..."):#加一个转圈动画
        time.sleep(2)
        result=st.session_state["service"].upload_by_str(file_content,file_name)
        st.subheader("上传结果：")
        st.write(result)
