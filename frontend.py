
import streamlit as st
from backend import chatbot
from langchain_core.messages import HumanMessage


# ADDED: Page configuration
st.set_page_config(
    page_title="LangGraph AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# ADDED: Custom CSS
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #111827;
    color: #F9FAFB;
}

/* Main heading */
.main-heading {
    text-align: center;
    font-size: 36px;
    font-weight: 700;
    color: #A78BFA;
    margin-top: 15px;
    margin-bottom: 5px;
}

/* Subtitle */
.sub-heading {
    text-align: center;
    color: #9CA3AF;
    font-size: 15px;
    margin-bottom: 30px;
}

/* Chat message containers */
[data-testid="stChatMessage"] {
    background-color: #1F2937;
    border: 1px solid #374151;
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 12px;
}

/* Chat input */
[data-testid="stChatInput"] {
    border: 1px solid #8B5CF6;
    border-radius: 15px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #1F2937;
}

/* Buttons */
.stButton button {
    border-radius: 10px;
    border: 1px solid #8B5CF6;
}

/* Footer */
.footer {
    text-align: center;
    color: #6B7280;
    font-size: 12px;
    margin-top: 30px;
}

</style>
""", unsafe_allow_html=True)


# ADDED: Sidebar
with st.sidebar:
    st.markdown("## 🤖 LangGraph AI")
    st.caption("Your personal AI assistant")

    st.divider()

    st.markdown("### About")
    st.write(
        "An intelligent chatbot powered by "
        "Google Gemini and LangGraph."
    )

    st.divider()

    st.markdown("### Technologies")
    st.markdown("""
    - 🐍 Python
    - 🦜 LangGraph
    - ✨ Gemini API
    - 🎈 Streamlit
    """)

    st.divider()
    st.caption("Developed by Madhusudan")


# ADDED: Main heading
st.markdown(
    '<div class="main-heading">🤖 AI Chat Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-heading">'
    'Ask anything. Let AI help you.'
    '</div>',
    unsafe_allow_html=True
)


# YOUR ORIGINAL CODE STARTS HERE

thread_id='1'
CONFIG={'configurable':{'thread_id':thread_id}}
user_input=st.chat_input("Type here")

if 'message_history' not in st.session_state:
    st.session_state['message_history']=[]

for message in st.session_state['message_history']:
    with st.chat_message(message["role"]):
        st.text(message["content"])

if user_input:
    st.session_state['message_history'].append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.text(user_input)
    
    
    response=chatbot.invoke({'messages':HumanMessage(content=user_input)},config=CONFIG)
    ai_message=response['messages'][-1].content
    if isinstance(ai_message, list):
        ai_message = "".join(
            block.get("text", "")
            for block in ai_message
            if isinstance(block, dict)
        )
    st.session_state['message_history'].append({"role": "assistant", "content": ai_message})
    with st.chat_message("assistant"):
        st.text(ai_message)


# ADDED: Footer
st.markdown("""
<div class="footer">
    Built with ❤️ using LangGraph + Gemini API + Streamlit
</div>
""", unsafe_allow_html=True)





















# import streamlit as st
# from backend import chatbot
# from langchain_core.messages import HumanMessage



# thread_id='1'
# CONFIG={'configurable':{'thread_id':thread_id}}
# user_input=st.chat_input("Type here")

# if 'message_history' not in st.session_state:
#     st.session_state['message_history']=[]

# for message in st.session_state['message_history']:
#     with st.chat_message(message["role"]):
#         st.text(message["content"])

# if user_input:
#     st.session_state['message_history'].append({"role": "user", "content": user_input})
#     with st.chat_message("user"):
#         st.text(user_input)
    
    
#     response=chatbot.invoke({'messages':HumanMessage(content=user_input)},config=CONFIG)
#     ai_message=response['messages'][-1].content
#     if isinstance(ai_message, list):
#         ai_message = "".join(
#             block.get("text", "")
#             for block in ai_message
#             if isinstance(block, dict)
#         )
#     st.session_state['message_history'].append({"role": "assistant", "content": ai_message})
#     with st.chat_message("assistant"):
#         st.text(ai_message)
