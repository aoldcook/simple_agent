from langchain_community.document_loaders import CSVLoader

loader=CSVLoader(
    file_path="P3 LangChainRAG开发\data\stu.csv",
    csv_args={
        "delimiter":",",#指定分隔符
        "quotechar":'"',#指定带有分隔符文本的引号包围是单引号还是双引号
        #如果数据中包含引号字符，需要指定引号字符，否则会报错
        #"fieldnames":["姓名","年龄","性别","班级","学号","手机号","邮箱"],
    },
    encoding="utf-8",
)

for document in loader.lazy_load():
    print(document)