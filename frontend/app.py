import streamlit as st
import requests

API_URL = "http://localhost:8000/api/v1"

st.set_page_config(
    page_title="Travel Reimbursement Assistant", 
    page_icon="✈️",
    layout="wide"
)

# Custom CSS for premium feel
st.markdown("""
<style>
    .stApp {
        background-color: #0e1117;
        color: #e0e0e0;
        font-family: 'Inter', sans-serif;
    }
    .main .block-container {
        padding-top: 2rem;
        max-width: 800px;
    }
    .stChatInputContainer {
        border-radius: 12px;
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    h1 {
        background: -webkit-linear-gradient(45deg, #FF6B6B, #4ECDC4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        text-align: center;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

st.title("✈️ Travel Reimbursement Assistant")

# Sidebar for Upload
with st.sidebar:
    st.markdown("### 📄 Document Upload")
    st.markdown("Upload travel policies or guidelines here to update the assistant's knowledge base.")
    uploaded_file = st.file_uploader("", type=["pdf", "docx"], label_visibility="collapsed")
    if st.button("Process Document", type="primary", use_container_width=True):
        if uploaded_file is not None:
            with st.spinner("Processing document..."):
                files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                try:
                    response = requests.post(f"{API_URL}/upload", files=files)
                    if response.status_code == 200:
                        st.success("✨ Document successfully added to knowledge base!")
                    else:
                        st.error(f"Error processing document: {response.text}")
                except requests.exceptions.ConnectionError:
                    st.error("Failed to connect to backend. Make sure the FastAPI server is running.")
        else:
            st.warning("Please upload a file first.")

# Chat Interface
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat Input
if prompt := st.chat_input("Ask a question about travel reimbursement..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Retrieving policy details..."):
            try:
                res = requests.post(f"{API_URL}/query", json={"query": prompt})
                if res.status_code == 200:
                    data = res.json()
                    answer = data["answer"]
                    sources = data.get("sources", [])
                    
                    response_text = answer
                    if sources:
                        source_list = ", ".join([f"`{s}`" for s in sources])
                        response_text += f"\n\n---\n**Sources:** {source_list}"
                        
                    st.markdown(response_text)
                    st.session_state.messages.append({"role": "assistant", "content": response_text})
                else:
                    st.error(f"Error querying backend: {res.text}")
            except requests.exceptions.ConnectionError:
                st.error("Failed to connect to backend. Make sure the FastAPI server is running.")
