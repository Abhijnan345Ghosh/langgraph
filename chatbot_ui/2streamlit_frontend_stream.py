import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage


CONFIG = {'configurable': {'thread_id': 'thread-1'}}

# st.session_state -> dict ->   
# session state is a dictionary used in streamlit we add a key 'message_history' to it to save the conversation history
if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

# loading the conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])


user_input = st.chat_input('Type here')

if user_input:

    # first add the message to message_history
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.text(user_input)

    with st.chat_message('assistant'):
        ai_message = st.write_stream(
            message_chunk.content for message_chunk, metadata in chatbot.stream(
                    {'messages': [HumanMessage(content=user_input) ]},
                    config= {'configurable': {'thread_id': 'thread-1'}},
                    stream_mode= 'messages'
            )
        )
    st.session_state['message_history' ].append({'role': 'assistant', 'content': ai_message})



'''
POINTS :->
- st.chat_message is used to display chat messages in the Streamlit UI.
- st.chat_input is used to create an input box for the user to type their messages.
- st.text is used to render the text content of each message.
- st.session_state is used to maintain the state of the conversation history across user interactions.
- st.write_stream is a hypothetical function that streams content to the UI as it is received.
'''

'''
ai_message = ""

with st.chat_message("assistant"):
    for chunk, metadata in chatbot.stream(
        {"messages": [HumanMessage(content=user_input)]},
        config={"configurable": {"thread_id": "thread-1"}},
        stream_mode="messages",
    ):
        if chunk.content:
            st.write(chunk.content, end="")
            ai_message += chunk.content

st.session_state["message_history"].append(
    {"role": "assistant", "content": ai_message}
)
'''