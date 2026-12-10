from collections.abc import Iterator

from agentic_chatbot_db_backend import (
    chatbot,
    get_all_threads,
    get_chat_title as get_saved_chat_title,
    save_chat_title,
)
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_core.runnables import RunnableConfig
import streamlit as st
import uuid

# Generate a unique thread ID for each new conversation
def generate_thread_id():
    return str(uuid.uuid4())



# Add a new thread ID to the conversation list
def add_thread(thread_id):

    # Prevent the same thread from being added multiple times
    if thread_id not in st.session_state["chat_threads"]:
        st.session_state["chat_threads"].append(thread_id)

# Create a completely new chat conversation
def reset_chat():

    # Generate and assign a new thread ID
    st.session_state["thread_id"] = generate_thread_id()

    # Clear the current chat messages from the UI
    st.session_state["message_history"] = []

    # Add the new thread to the conversation list
    add_thread(st.session_state["thread_id"])



# Load a previous conversation from the LangGraph checkpointer
def load_conversation(thread_id):

    # Get the saved state for the selected thread
    state = chatbot.get_state(
        config={
            "configurable": {
                "thread_id": thread_id
            }
        }
    )

    # Return saved messages
    # Return an empty list if no messages are available
    return state.values.get("messages", [])


def format_chat_title(first_message: str) -> str:
    title = " ".join(first_message.split())
    if not title:
        return ""
    if len(title) > 40:
        return f"{title[:37].rstrip()}..."
    return title


def get_chat_title(thread_id: str) -> str:
    title = st.session_state["chat_titles"].get(thread_id)
    if title is None or title == "New chat":
        title = get_saved_chat_title(thread_id)

        if not title:
            messages = load_conversation(thread_id)
            first_message = next(
                (
                    message.text
                    for message in messages
                    if isinstance(message, HumanMessage) and message.text.strip()
                ),
                "",
            )
            title = format_chat_title(first_message)

            if title:
                save_chat_title(thread_id, title)

        st.session_state["chat_titles"][thread_id] = title
    return title


def response_stream(user_message: str, config: RunnableConfig) -> Iterator[str]:
    for stream_item in chatbot.stream(
        {"messages": [HumanMessage(content=user_message)]},
        config=config,
        stream_mode="messages",
    ):
        if not isinstance(stream_item, tuple) or len(stream_item) != 2:
            raise TypeError("The chat stream returned an unexpected item.")

        message_chunk, metadata = stream_item
        if not isinstance(message_chunk, BaseMessage) or not isinstance(metadata, dict):
            raise TypeError("The chat stream returned invalid message metadata.")

        if metadata.get("langgraph_node") == "chat_node" and message_chunk.text:
            yield message_chunk.text



# Display the main application title
st.title("Agentic Chatbot with LangGraph")


# Create message_history when the app runs for the first time
if "message_history" not in st.session_state:
    st.session_state["message_history"] = []


# Create a thread ID when the app runs for the first time
if "thread_id" not in st.session_state:
    st.session_state["thread_id"] = generate_thread_id()


# Create a list for storing all conversation thread IDs
if "chat_threads" not in st.session_state:
    st.session_state["chat_threads"] = get_all_threads()

if "chat_titles" not in st.session_state:
    st.session_state["chat_titles"] = {}



# Add the current thread to the conversation list
add_thread(st.session_state["thread_id"])


# ========================= Sidebar threading feature =========================

# Display the sidebar title
st.sidebar.title("My Conversations")


# Create a button for starting a new conversation
if st.sidebar.button("Start a new chat"):

    # Reset the current chat and create a new thread
    reset_chat()

    # Rerun the Streamlit app to update the interface
    st.rerun()




# Display all conversation threads in reverse order
# This shows the newest conversation first
untitled_chat_count = 0
for thread_id in st.session_state["chat_threads"][::-1]:
    title = get_chat_title(thread_id)
    if title:
        button_label = title
    else:
        untitled_chat_count += 1
        button_label = (
            "New chat"
            if untitled_chat_count == 1
            else f"New chat ({untitled_chat_count})"
        )

    # Create one sidebar button for every conversation
    if st.sidebar.button(
        button_label,
        key=thread_id
    ):

        # Set the selected thread as the current thread
        st.session_state["thread_id"] = thread_id

        # Load the messages saved under the selected thread
        messages = load_conversation(thread_id)

        # Temporary list for converting LangChain messages
        # into Streamlit's required message format
        temp_messages = []


        # Loop through all saved messages
        for message in messages:

            # Check whether the message was sent by the user
            if isinstance(message, HumanMessage):
                role = "user"

            # Check whether the message was sent by the AI
            elif isinstance(message, AIMessage):
                role = "assistant"

            # Ignore other message types, such as ToolMessage
            else:
                continue


            # Convert the LangChain message into a dictionary
            temp_messages.append({
                "role": role,
                "content": message.text
            })


        # Replace the current UI history with the selected conversation
        st.session_state["message_history"] = temp_messages

        # Rerun the application to display the loaded messages
        st.rerun()



# ========================= Main chat interface =========================

# Display all messages from the currently selected conversation
for message in st.session_state["message_history"]:

    # Create either a user chat bubble or assistant chat bubble
    with st.chat_message(message["role"]):
        if message["role"] == "assistant":
            st.markdown(message["content"])
        else:
            st.text(message["content"])



# Create the chat input box
user_input = st.chat_input("Type here")


# Run this block after the user submits a message
if user_input:

    thread_id = st.session_state["thread_id"]
    title = format_chat_title(user_input)
    st.session_state["chat_titles"][thread_id] = title
    save_chat_title(thread_id, title)

    # Save the user's message in Streamlit session state
    st.session_state["message_history"].append({
        "role": "user",
        "content": user_input
    })


    # Display the user's message in the chat interface
    with st.chat_message("user"):
        st.text(user_input)


    # Pass the current thread ID to LangGraph
    # LangGraph uses this ID to save and retrieve conversation memory

    CONFIG: RunnableConfig = {
        "configurable": {"thread_id": st.session_state["thread_id"]},
        "metadata": {
            "thread_id": st.session_state["thread_id"]
        },
        "run_name": "chat_trace",
    }



    # Create the assistant chat-message container
    with st.chat_message("assistant"):
        ai_message = st.write_stream(response_stream(user_input, CONFIG))


    # Save the complete assistant response in Streamlit session state
    st.session_state["message_history"].append({
        "role": "assistant",
        "content": ai_message
    })
    st.rerun()