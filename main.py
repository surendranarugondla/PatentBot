import streamlit as st
import uuid
from orchestrator_agent import orchestrator

st.set_page_config(page_title="Patent Bot", page_icon="🔍", layout="wide")

st.title("🔍 Patent Bot - Multi-Agent Patent Search")

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = str(uuid.uuid4())

# Display messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])



# Chat input
if prompt := st.chat_input("Enter patent number or describe technology..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        with st.spinner("Searching patents..."):
            response = orchestrator.process_request(prompt)
        st.markdown(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})

# Sidebar
with st.sidebar:
    st.title("Patent Bot")
    st.markdown("**Multi-Agent Patent Search System**")
    
    st.markdown("### Features:")
    st.markdown("- Patent number search (US, EP, WO, etc.)")
    st.markdown("- Technology description search")
    st.markdown("- Multi-source patent databases")
    st.markdown("- AI-powered similarity ranking")
    
    st.markdown("### Powered by:")
    st.markdown("- LangChain Framework")
    st.markdown("- Cohere LLM")
    st.markdown("- SerpAPI (Google Patents)")
    st.markdown("- Tavily Search")
    
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()