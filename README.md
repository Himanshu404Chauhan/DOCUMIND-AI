# 📚 DOCUMIND AI – Intelligent PDF Document Assistant

**Transform static PDF documents into an intelligent, conversational knowledge base using Agentic RAG.**

DOCUMIND AI is an AI-powered document intelligence application that allows users to upload multiple PDF documents and interact with their content through natural language conversations.

Built using **Streamlit, LangChain, LangGraph, Google Gemini Embeddings, and Groq LLM**, DOCUMIND AI retrieves relevant document information and generates contextual answers using an AI agent.

## 🚀 Features

- 📄 **Multiple PDF Uploads:** Upload multiple PDF documents simultaneously.
- 🧠 **Intelligent Document Processing:** Automatically loads, splits, and processes PDF content.
- 🔍 **Semantic Search:** Retrieves relevant information using vector embeddings.
- 🤖 **Agentic RAG Architecture:** Uses an AI agent with a document retrieval tool.
- 💬 **Conversational Interface:** Ask questions about your uploaded documents in natural language.
- ⚡ **Fast AI Responses:** Powered by Groq inference.
- 🧩 **Context-Aware Answers:** Generates responses using retrieved document context.
- 🖥️ **Interactive Dashboard:** Modern dark-themed Streamlit interface.
- 🗂️ **Session-Based Chat History:** Maintains conversation history during the active session.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend and web application |
| LangChain | LLM orchestration and tools |
| LangGraph | Agent execution and memory checkpointing |
| Google Gemini Embeddings | Text vectorization |
| Groq | LLM inference |
| InMemoryVectorStore | Vector storage and similarity search |
| PyPDFDirectoryLoader | PDF document loading |
| RecursiveCharacterTextSplitter | Text chunking |
| python-dotenv | Environment variable management |

## 🏗️ System Architecture

```text
             USER
               |
               v
       Streamlit Interface
               |
               v
         Upload PDF Files
               |
               v
       PDF Document Loader
               |
               v
      Recursive Text Splitter
       (1000 / 200 overlap)
               |
               v
      Gemini Embedding Model
               |
               v
        InMemory Vector Store
               |
               v
          User Question
               |
               v
          LangGraph Agent
               |
               v
       retrieve_context Tool
               |
               v
       Semantic Similarity
          Search (Top 3)
               |
               v
          Groq LLM
               |
               v
        Contextual Answer
               |
               v
        Streamlit Chat UI
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/documind-ai.git
```

```bash
cd documind-ai
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_google_api_key
GROQ_API_KEY=your_groq_api_key
```

Get your API keys:

- Google AI Studio: https://aistudio.google.com/
- Groq Console: https://console.groq.com/

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📁 Project Structure

```text
DOCUMIND-AI/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env                   # API credentials (not committed)
├── .gitignore             # Git ignored files
├── README.md              # Project documentation
│
└── doc_files/             # Uploaded PDF documents
```

## 🧪 How It Works

1. Upload one or more PDF documents using the sidebar.
2. Click on **Process Documents** to create the knowledge base.
3. The application extracts text from PDFs.
4. Text is divided into smaller chunks with overlapping context.
5. Google Gemini generates embeddings for each chunk.
6. Embeddings and document chunks are stored in an in-memory vector store.
7. Ask questions through the chat interface.
8. The LangGraph-powered agent invokes the `retrieve_context` tool.
9. The tool retrieves the top 3 semantically relevant document chunks.
10. Groq LLM generates an answer based on the available context.

## 🧠 RAG Configuration

| Parameter | Configuration |
|---|---|
| Chunk Size | 1000 |
| Chunk Overlap | 200 |
| Embedding Model | gemini-embedding-001 |
| Vector Store | InMemoryVectorStore |
| Retrieval Strategy | Similarity Search |
| Retrieved Documents | Top 3 |
| LLM | openai/gpt-oss-20b |
| Agent Framework | LangChain + LangGraph |

## 🔐 Environment & Security

- API credentials are stored in environment variables.
- `.env` should never be committed to GitHub.
- Uploaded PDF files are processed locally by the application.
- Vector embeddings are maintained in memory and are not persistent across application restarts.

## 🔮 Future Improvements

- [ ] Persistent vector database using FAISS, Chroma, or Pinecone.
- [ ] Support for Word, TXT, and other document formats.
- [ ] Document-specific source citations and page references.
- [ ] User authentication and document management.
- [ ] Downloadable AI-generated summaries.
- [ ] Conversation export functionality.
- [ ] Cloud deployment.
- [ ] Improved conversation memory across sessions.

## 👨‍💻 Author

**YOUR NAME**

AI/ML & Generative AI Developer

GitHub: https://github.com/YOUR_USERNAME

LinkedIn: https://linkedin.com/in/YOUR_USERNAME

---

⭐ If you find DOCUMIND AI useful, consider giving this repository a star!

**Built with ❤️ using Python, LangChain, LangGraph, Gemini & Groq.**
