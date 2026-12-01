import streamlit as st
import os
from llm_client import NemotronClient
from rag_engine import load_vector_db
from dotenv import load_dotenv

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="NyayaSetu | AI Public Defender",
    page_icon="⚖️",
    layout="wide"
)

# Custom CSS for "Clean White/Navy" theme
st.markdown("""
<style>
    .main {
        background-color: #F8F9FA;
    }
    .stApp {
        color: #1A2238;
    }
    .stSidebar {
        background-color: #1A2238;
        color: white;
    }
    .stSidebar .stMarkdown {
        color: white;
    }
    .stButton>button {
        background-color: #1A2238;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 24px;
        font-weight: 600;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #2A3B5F;
        border: none;
    }
    .header-text {
        color: #1A2238;
        font-weight: 800;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border: 1px solid #E9ECEF;
        margin-bottom: 20px;
    }
    .disclaimer {
        font-size: 0.8rem;
        color: #6C757D;
        text-align: center;
        margin-top: 2rem;
        padding: 1rem;
        border-top: 1px solid #E9ECEF;
    }
</style>
""", unsafe_allow_html=True)

# Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

if "vector_db" not in st.session_state:
    with st.spinner("Initializing legal database..."):
        try:
            st.session_state.vector_db = load_vector_db()
        except:
            st.session_state.vector_db = None

# Sidebar
with st.sidebar:
    st.title("⚖️ NyayaSetu")
    st.markdown("---")
    st.subheader("Features")
    app_mode = st.radio("Choose a tool", ["Legal Chat Assistant", "Document Simplifier", "Procedural Roadmap"])
    
    st.markdown("---")
    st.markdown("**About**")
    st.info("NyayaSetu is an AI-powered portal designed to make legal information accessible to everyone.")

# Main Header
st.markdown("<h1 class='header-text'>NyayaSetu: AI Public Defender</h1>", unsafe_allow_html=True)

if app_mode == "Legal Chat Assistant":
    st.subheader("💬 Legal Chat Assistant")
    st.write("Ask questions about Indian laws, your rights, or legal procedures.")
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat Input
    if prompt := st.chat_input("What is your legal query?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            if st.session_state.vector_db:
                # Retrieval
                docs = st.session_state.vector_db.similarity_search(prompt, k=4)
                context = "\n\n".join([doc.page_content for doc in docs])
                
                # LLM Call
                llm = NemotronClient()
                messages = [
                    {"role": "system", "content": "You are NyayaSetu, an AI Public Defender. Use the following legal context to answer the user's question. Be helpful, professional, and explain complex terms. Context:\n" + context},
                    {"role": "user", "content": prompt}
                ]
                
                response_placeholder = st.empty()
                full_response = ""
                
                # Support streaming
                completion = llm.get_completion(messages)
                for chunk in completion:
                    if chunk.choices and chunk.choices[0].delta.content:
                        full_response += chunk.choices[0].delta.content
                        response_placeholder.markdown(full_response + "▌")
                
                response_placeholder.markdown(full_response)
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            else:
                st.error("Legal database not found. Please run the indexing script first.")

elif app_mode == "Document Simplifier":
    st.subheader("📄 Document Simplifier")
    st.write("Upload a legal document or paste text to simplify it.")
    
    uploaded_file = st.file_uploader("Upload PDF", type="pdf")
    pasted_text = st.text_area("Or paste legal text here", height=200)
    
    if st.button("Simplify"):
        if uploaded_file or pasted_text:
            with st.spinner("Analyzing and simplifying..."):
                input_text = pasted_text # Placeholder for PDF extraction
                if uploaded_file:
                    import pypdf
                    reader = pypdf.PdfReader(uploaded_file)
                    input_text = ""
                    for page in reader.pages:
                        input_text += page.extract_text()
                
                llm = NemotronClient()
                messages = [
                    {"role": "system", "content": "You are a legal document simplifier. Your task is to explain the following legal text in plain English (or Hindi if requested), highlighting key obligations, rights, and risks. Avoid jargon."},
                    {"role": "user", "content": input_text[:4000]} # Limit for demo
                ]
                
                response = llm.get_completion(messages, stream=False)
                st.markdown("### Simplified Explanation")
                st.info(response.choices[0].message.content)
        else:
            st.warning("Please provide some text or a document.")

elif app_mode == "Procedural Roadmap":
    st.subheader("🗺️ Procedural Roadmap")
    st.write("Get a step-by-step flow for legal procedures.")
    
    procedure = st.selectbox("Select a procedure", [
        "Filing a First Information Report (FIR)",
        "Filing a Consumer Complaint",
        "How to respond to a Legal Notice",
        "Steps for Name Change",
        "Applying for Legal Aid"
    ])
    
    if st.button("Generate Roadmap"):
        with st.spinner(f"Generating steps for {procedure}..."):
            llm = NemotronClient()
            messages = [
                {"role": "system", "content": "You are a legal procedural expert. Provide a step-by-step guide for the requested procedure in India. Use a numbered list and be clear about which documents are needed at each step."},
                {"role": "user", "content": f"How to: {procedure}"}
            ]
            response = llm.get_completion(messages, stream=False)
            st.markdown(f"### Steps for {procedure}")
            st.success(response.choices[0].message.content)

# Disclaimer
st.markdown("""
<div class='disclaimer'>
    <b>Disclaimer:</b> NyayaSetu provides information for educational purposes only. It is NOT a substitute for professional legal advice. 
    Always consult with a qualified legal professional for your specific situation.
</div>
""", unsafe_allow_html=True)
