import streamlit as st
import os

from rag import ask_financial_advisor
from finance_api import get_gold_price, get_nifty
from charts import gold_chart, nifty_chart
from risk_analysis import analyze_risk

st.set_page_config(
    page_title="AI Financial Adviser",
    page_icon="🤖",
    layout="wide"
)

# 1. Layout Structure: Put configuration in a Sidebar
with st.sidebar:
    st.title("⚙️ Configuration")
    live_market = st.checkbox("Enable Live Market")
    
    st.subheader("📂 Document Management")
    uploaded = st.file_uploader(
        "Upload Financial PDFs", 
        type=["pdf"], 
        accept_multiple_files=True
    )
    if uploaded:
        st.success(f"{len(uploaded)} file(s) staged successfully.")

# 2. Main Window Application Branding
st.title("🤖 AI Financial Adviser")
st.write("Ask finance questions using RBI Reports, SEBI Guidelines, and uploaded Finance PDFs.")

# 3. Initialize Conversation Session Memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# 4. Display Existing Chat Messages on Page Rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. Handle Live User Chat Execution Window
if prompt := st.chat_input("Ask something about financial regulations..."):
    # Display human user submission
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Process through your custom RAG module import logic
    with st.chat_message("assistant"):
        with st.spinner("Analyzing regulatory vectors..."):
            # Execute your imported RAG logic 
            response = ask_financial_advisor(prompt)
            st.markdown(response)
            
    # Commit response to memory array
    st.session_state.messages.append({"role": "assistant", "content": response})
    