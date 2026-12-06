from collections.abc import Iterator

from agentic_chatbot_backend import ChatState, chatbot
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_core.runnables import RunnableConfig
import streamlit as st

st.set_page_config(page_title="Agentic Chatbot with LangGraph")
st.title("Agentic Chatbot with LangGraph")

CONFIG: RunnableConfig = {'configurable': {'thread_id': 'thread-1'}}


def response_stream(user_message: str) -> Iterator[str]:
    input_state: ChatState = {'messages': [HumanMessage(content=user_message)]}
    for stream_item in chatbot.stream(
        input_state,
        config=CONFIG,
        stream_mode='messages',
    ):
        if not isinstance(stream_item, tuple) or len(stream_item) != 2:
            raise TypeError("The chat stream returned an unexpected item.")

        chunk, metadata = stream_item
        if not isinstance(chunk, BaseMessage) or not isinstance(metadata, dict):
            raise TypeError("The chat stream returned invalid message metadata.")

        if metadata.get('langgraph_node') == 'chat_node' and chunk.text:
            yield chunk.text


if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []



# loading the conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        if message['role'] == 'assistant':
            st.markdown(message['content'])
        else:
            st.text(message['content'])



user_input = st.chat_input('Ask a question')

if user_input:
    # first add the message to message_history
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.text(user_input)


    # first add the message to message_history
    with st.chat_message('assistant'):
        ai_message = st.write_stream(response_stream(user_input))

    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})
