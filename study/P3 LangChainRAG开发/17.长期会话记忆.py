import os,json
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_core.messages import messages_from_dict,message_to_dict
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_community.chat_models import ChatTongyi
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser



class FileChatMessageHistory(BaseChatMessageHistory):
    def __init__(self,session_id,storage_file_path:str):
        self.storage_file_path=storage_file_path
        self.session_id=session_id
        os.makedirs(self.storage_file_path,exist_ok=True)
        self.file_path=os.path.join(self.storage_file_path,f"{self.session_id}.json")

    @property
    def messages(self):
        try:
            with open(self.file_path,'r',encoding='utf-8') as f:
                messages=json.load(f)
                return messages_from_dict(messages)
        except FileNotFoundError:
            return []

    def add_messages(self,messages):
        all_messages=list(self.messages)
        all_messages.extend(messages)
        new_messages=[message_to_dict(msg) for msg in all_messages]
        with open(self.file_path,'w',encoding='utf-8') as f:
            json.dump(new_messages,f)

    def clear(self)->None:
        with open(self.file_path,'w',encoding='utf-8') as f:
            json.dump([],f)

model=ChatTongyi(model="qwen3-max",api_key="sk-e716e7b1d65e4be5bbd222b75379ed5b")

chat_template=ChatPromptTemplate.from_messages(
    [
        ("system","你需要根据用户的历史对话内容，来回答用户的问题。"),
        MessagesPlaceholder("history"),
        ("human","{input}"),
    ]
)

str_parser=StrOutputParser()

def print_prompt(full_prompt):
    print("="*20,full_prompt.to_string(),"="*20)
    return full_prompt

chain=chat_template|print_prompt|model|str_parser

def get_history(session_id):
    return FileChatMessageHistory(session_id=session_id,storage_file_path="./chat_history")

#通过RunnableWithMessageHistory来创建一个会话链
conversation_chain=RunnableWithMessageHistory(
    chain,#被附加历史信息的Runnable对象，通常是chain
    get_history,#获取历史会话的函数
    input_messages_key="input",#输入消息的key，默认是"input"
    history_messages_key="history",#历史消息的key，默认是"history"
)

if __name__=="__main__":
  #固定格式
  session_config={
    "configurable":{
        "session_id":"user-001",
    }
  }

  # 第一次对话
  response=conversation_chain.invoke(
    input={"input":"小明有两只猫"},
    config=session_config,
  )
  print(response)

  # 第二次对话
  response=conversation_chain.invoke(
    input={"input":"小刚有三只狗"},
    config=session_config,
  )
  print(response)

  # 第三次对话
  response=conversation_chain.invoke(
    input={"input":"一共有几只宠物？"},
    config=session_config,
  )
  print(response)
