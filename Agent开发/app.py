import time
import streamlit as st

from agent.react_agent import ReactAgent

st.title("智能扫地机器人客服")
st.divider()

if "agent" not in st.session_state:
    st.session_state["agent"] = ReactAgent()

if "messages" not in st.session_state:
    st.session_state["messages"] = []

for message in st.session_state["messages"]:
    st.chat_message(message["role"]).write(message["content"])

#用户输入提示词
prompt=st.chat_input()

if prompt:
    st.chat_message("user").write(prompt)
    st.session_state["messages"].append({"role": "user", "content": prompt})

    response_message=[]
    with st.spinner("智能客服思考中"):
        res_stream=st.session_state["agent"].execute_stream(prompt)

        def capture(generator,cache_list):
            for chunk in generator:
                cache_list.append(chunk)
                yield chunk

        st.chat_message("assistant").write_stream(capture(res_stream,response_message))
        st.session_state["messages"].append({"role": "assistant", "content": "".join(response_message)})
        st.success("智能客服思考完成")
        st.rerun()
