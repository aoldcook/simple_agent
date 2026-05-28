import json
import os
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage, message_to_dict, messages_from_dict
import config_data as config
def get_history(session_id):
    return FileChatMessageHistory(session_id,storage_file_path=config.chat_history_file_path)

class FileChatMessageHistory(BaseChatMessageHistory):
    def __init__(self,session_id,storage_file_path:str):
        self.session_id=session_id
        self.storage_file_path=storage_file_path
        os.makedirs(self.storage_file_path,exist_ok=True)
        self.file_path=os.path.join(self.storage_file_path,f"{self.session_id}.json")

    def add_messages(self,message):
        all_messages=list(self.messages)
        all_messages.extend(message)
        new_messages=[message_to_dict(msg) for msg in all_messages]
        try:
            with open(self.file_path,'w',encoding='utf-8') as f:
                json.dump(new_messages,f)
        except IOError as e:
            print(f"Error writing to file {self.file_path}: {e}")
    
    @property
    def messages(self):
        try:
            with open(self.file_path,"r",encoding="utf-8") as f:
                messages=json.load(f)# 返回值就是：list[字典]
                return messages_from_dict(messages)
        except FileNotFoundError:
            return []

    def clear(self):
        with open(self.file_path,'w',encoding='utf-8') as f:
            json.dump([],f)
