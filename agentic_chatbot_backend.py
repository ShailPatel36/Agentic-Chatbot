from os import getenv
from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph.message import add_messages


load_dotenv(override=True)

google_api_key = getenv("GOOGLE_API_KEY") or getenv("Gemini_API_KEY")
if not google_api_key:
    raise RuntimeError("Set GOOGLE_API_KEY or Gemini_API_KEY in .env.")

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    api_key=google_api_key,
)


class ChatState(TypedDict):

    messages: Annotated[list[BaseMessage], add_messages]



def chat_node(state: ChatState):
    #take user query from state
    messages = state['messages']
    # send to llm
    response = llm.invoke(messages)
    # response store state
    return {'messages': [response]}



checkpoint = MemorySaver()

graph = StateGraph(ChatState)

# add nodes
graph.add_node('chat_node', chat_node)

#add edges
graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node', END)


chatbot = graph.compile(checkpointer=checkpoint)




