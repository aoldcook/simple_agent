from langchain_community.document_loaders import JSONLoader

loader1=JSONLoader(
    file_path="P3 LangChainRAG开发\data\stu.json",#必填
    jq_schema=".",#jq_schema是一个jq查询字符串，用于从json中抽取内容,必填
    text_content=False,#告知jsonloader我抽取的内容不是字符串
)

document1=loader1.load()
print("document1:",document1)

loader2=JSONLoader(
    file_path="P3 LangChainRAG开发\data\stus.json",
    jq_schema=".[].name",#.[]表示遍历数组中的每个元素
    text_content=False,#告知jsonloader我抽取的内容不是字符串
)

document2=loader2.load()
print("document2:",document2)

loader3=JSONLoader(
    file_path="P3 LangChainRAG开发\data\stu_json_lines.json",
    jq_schema=".age",
    text_content=False,#告知jsonloader我抽取的内容不是字符串
    json_lines=True,#告知jsonloader我抽取的内容是json lines格式
)

document3=loader3.load()
print("document3:",document3)
