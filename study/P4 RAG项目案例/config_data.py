md5_file_path="./md5.txt"

api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b"

#lance db 配置
lance_db_path="F:\RAG_proj\study\P4 RAG项目案例\lancedb"
table_name="rag"

#text_splitter 配置
chunk_size=1000
chunk_overlap=100
separators=["\n\n","\n","。","！","？","、","，"]
max_split_char_number = 1000        # 文本分割的阈值

#retriever 配置
search_k=2

model_name="qwen3-max"
dashscope_model_name="text-embedding-v4"

chat_history_file_path="./chat_history"
session_config = {
    "configurable": {
        "session_id": "user_001",
    }
}
