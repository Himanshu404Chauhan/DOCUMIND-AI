
import os
from dotenv import load_dotenv

load_dotenv()

import streamlit as st

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_groq import ChatGroq
from langchain_community.vectorstores import InMemoryVectorStore
from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver


st.set_page_config(
    page_title="DOCUMIND AI",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #0b1020;
    color: #f1f5f9;
}
.block-container {
    padding-top: 2rem;
    max-width: 1150px;
}
[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263248;
}
.hero {
    padding: 30px;
    border: 1px solid #263248;
    border-radius: 18px;
    background: linear-gradient(120deg, #172554, #111827);
    margin-bottom: 25px;
}
.hero h1 {
    font-size: 38px;
    margin-bottom: 8px;
    color: white;
}
.hero p {
    color: #a5b4fc;
    font-size: 16px;
}
.stat {
    background: #151e30;
    padding: 18px;
    border: 1px solid #29364c;
    border-radius: 12px;
}
.stat-label {
    color: #94a3b8;
    font-size: 13px;
}
.stat-value {
    font-size: 23px;
    font-weight: 700;
    color: white;
}
.stChatMessage {
    border: 1px solid #29364c;
    border-radius: 12px;
    padding: 12px;
}
.stButton button {
    border-radius: 9px;
}
</style>
""", unsafe_allow_html=True)


defaults = {
    "document_uploaded": False,
    "agent": None,
    "vector_store": None,
    "messages": [],
    "file_names": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def process_document(path):

    loader = PyPDFDirectoryLoader(path)
    docs = loader.load()

    if not docs:
        raise ValueError("No readable PDF documents found.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001"
    )

    vector_db = InMemoryVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    llm = ChatGroq(
        model="openai/gpt-oss-20b"
    )

    @tool
    def retrieve_context(query: str):
        """Retrieve relevant information from uploaded PDF documents."""

        results = vector_db.similarity_search(
            query=query,
            k=3
        )

        return "\n\n".join(
            doc.page_content for doc in results
        )

    system_prompt = """
    You are DOCUMIND AI, a document intelligence assistant.

    Answer questions using information retrieved from uploaded PDFs.
    Always use retrieve_context for document-related questions.
    If the answer is not available in the documents, clearly say so.
    Do not invent facts.
    Give clear and structured answers.
    """

    memory = InMemorySaver()

    agent = create_agent(
        model=llm,
        tools=[retrieve_context],
        system_prompt=system_prompt,
        checkpointer=memory
    )

    st.session_state.agent = agent
    st.session_state.vector_store = vector_db
    st.session_state.document_uploaded = True

    return len(chunks)


with st.sidebar:

    st.markdown("## 📚 DOCUMIND AI")
    st.caption("Your intelligent document assistant")

    st.divider()

    st.markdown("### Upload Knowledge Base")

    uploaded_files = st.file_uploader(
        "Upload PDF documents",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("⚡ Process Documents", use_container_width=True):

        if not uploaded_files:
            st.warning("Please upload at least one PDF.")
        else:
            try:
                os.makedirs("./doc_files", exist_ok=True)

                for filename in os.listdir("./doc_files"):
                    if filename.lower().endswith(".pdf"):
                        os.remove(os.path.join("./doc_files", filename))

                for file in uploaded_files:
                    with open(
                        os.path.join("./doc_files", file.name), "wb"
                    ) as f:
                        f.write(file.getvalue())

                with st.spinner("Building your AI knowledge base..."):
                    chunk_count = process_document("./doc_files")

                st.session_state.file_names = [
                    file.name for file in uploaded_files
                ]
                st.session_state.messages = []

                st.success(
                    f"Knowledge base ready! {chunk_count} chunks indexed."
                )

                st.rerun()

            except Exception as e:
                st.error(f"Processing failed: {e}")

    st.divider()

    if st.session_state.document_uploaded:

        st.markdown("### System Status")
        st.success("Knowledge Base Active")

        st.markdown("### Uploaded Documents")

        for filename in st.session_state.file_names:
            st.markdown(f"📄 {filename}")

        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

    else:
        st.info("Upload PDFs to activate your AI assistant.")

    st.divider()
    st.caption("Powered by LangChain • LangGraph • Gemini • Groq")


st.markdown("""
<div class="hero">
    <h1>DOCUMIND AI ✨</h1>
    <p>Transform static documents into an intelligent,
    conversational knowledge base.</p>
</div>
""", unsafe_allow_html=True)


col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="stat">
        <div class="stat-label">SYSTEM</div>
        <div class="stat-value">RAG + AGENT</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="stat">
        <div class="stat-label">DOCUMENTS</div>
        <div class="stat-value">{len(st.session_state.file_names)}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    status = "ONLINE" if st.session_state.document_uploaded else "WAITING"
    st.markdown(f"""
    <div class="stat">
        <div class="stat-label">ASSISTANT STATUS</div>
        <div class="stat-value">{status}</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()


st.markdown("### 💬 Chat with your Documents")
st.caption("Ask questions and get answers grounded in your uploaded knowledge base.")

if not st.session_state.document_uploaded:

    st.info("👈 Upload and process PDF documents from the sidebar to get started.")

    st.markdown("#### What can DOCUMIND AI do?")

    c1, c2, c3 = st.columns(3)

    c1.markdown("📖 **Understand**\n\nExtract relevant information from PDFs.")
    c2.markdown("🔎 **Retrieve**\n\nFind context using semantic similarity.")
    c3.markdown("🤖 **Reason**\n\nAnswer questions through an AI agent.")

else:

    if not st.session_state.messages:

        st.markdown("#### Try asking")

        suggestions = [
            "Summarize the uploaded documents.",
            "What are the key topics covered?",
            "Find important information about the main subject."
        ]

        cols = st.columns(3)

        for i, question in enumerate(suggestions):
            if cols[i].button(question, use_container_width=True):
                st.session_state.pending_query = question
                st.rerun()

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    query = st.chat_input("Ask anything about your documents...")

    if "pending_query" in st.session_state:
        query = st.session_state.pop("pending_query")

    if query:

        st.session_state.messages.append({
            "role": "user",
            "content": query
        })

        with st.chat_message("user"):
            st.markdown(query)

        with st.chat_message("assistant"):
            with st.spinner("Analyzing your documents..."):

                try:
                    response = st.session_state.agent.invoke(
                        {"messages": [{"role": "user", "content": query}]},
                        {"configurable": {"thread_id": "documind-session"}}
                    )

                    answer = response["messages"][-1].content

                except Exception as e:
                    answer = f"Something went wrong: {e}"

            st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })
