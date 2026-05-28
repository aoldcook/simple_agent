from langchain_core.prompts import FewShotPromptTemplate,PromptTemplate
from langchain_community.llms.tongyi import Tongyi

model=Tongyi(model="qwen-max",api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b")

example_template=PromptTemplate.from_template(
    "单词：{word}，反义词：{antonym}"
)

examples_data=[
    {"word":"热","antonym":"冷"},
    {"word":"快","antonym":"慢"},
]


fewshot_template=FewShotPromptTemplate(
    example_prompt=example_template,
    examples=examples_data,
    prefix="请为我提供以下单词的反义词：",
    suffix="单词：{input}",
    input_variables=["input"],
)

prompt_text=fewshot_template.invoke(input={'input':"左"}).to_string()

print(model.invoke(input=prompt_text))
