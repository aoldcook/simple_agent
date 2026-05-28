from langchain_community.document_loaders import PyPDFLoader

loader1=PyPDFLoader(
    file_path="P3 LangChainRAG开发\data\pdf1.pdf",
    mode="page",#指定加载模式为"page"，表示按页面加载,"single"表示按单页加载
)

doc1=loader1.lazy_load()

for doc in doc1:
    print("="*20)
    print(doc)
    print("="*20)

loader2=PyPDFLoader(
    file_path="P3 LangChainRAG开发\data\pdf2.pdf",
    mode="page",
    password="itheima",#指定PDF文件的密码
)