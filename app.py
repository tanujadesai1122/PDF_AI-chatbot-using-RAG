
import streamlit as st
import os
import uuid

from src.document_processor import process_document
from src.text_splitter import split_text
from src.embedding_manager import generate_embeddings
from src.vector_database import VectorDatabase
from src.rag_engine import RAGEngine
from src.summarizer import DocumentSummarizer
from src.exam_answer import ExamAnswerGenerator
from src.chat_manager import ChatManager


# Page configuration
st.set_page_config(
    page_title="PDF AI Chatbot",
    page_icon="📚",
    layout="wide"
)
# Load custom CSS
with open("assets/style.css", "r", encoding="utf-8") as file:
    st.markdown(
        f"<style>{file.read()}</style>",
        unsafe_allow_html=True
    )

st.title("📚 PDF AI Chatbot")
st.write("Upload documents and chat with your AI assistant.")

# Session state
if "vector_db" not in st.session_state:
    st.session_state.vector_db = None

if "documents" not in st.session_state:
    st.session_state.documents = []

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_id" not in st.session_state:
    st.session_state.chat_id = str(uuid.uuid4())

chat_manager = ChatManager()


# Sidebar
with st.sidebar:
    st.header("📂 Upload Documents")

    uploaded_files = st.file_uploader(
        "Upload PDF, DOCX or TXT files",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    if st.button("Process Documents", use_container_width=True):
        if not uploaded_files:
            st.warning("Please upload at least one document.")
        else:
            all_documents = []

            with st.spinner("Processing documents..."):
                os.makedirs("uploads", exist_ok=True)

                for uploaded_file in uploaded_files:
                    file_path = os.path.join(
                        "uploads", uploaded_file.name
                    )

                    with open(file_path, "wb") as file:
                        file.write(uploaded_file.getbuffer())

                    extracted = process_document(file_path)
                    all_documents.extend(extracted)

                chunks = split_text(all_documents)

                texts = [chunk["text"] for chunk in chunks]
                embeddings = generate_embeddings(texts)

                db = VectorDatabase(dimension=3072)
                db.add_documents(chunks, embeddings)

                st.session_state.vector_db = db
                st.session_state.documents = all_documents
                st.session_state.messages = []

            st.success(
                f"Successfully processed {len(uploaded_files)} document(s)!"
            )

    st.divider()

    st.header("💬 Chat History")

    saved_chats = chat_manager.list_chats()

    for chat in saved_chats:
        chat_id = chat.get("chat_id")

        if st.button(
            f"Chat: {chat_id[:8]}",
            key=f"chat_{chat_id}"
        ):
            loaded = chat_manager.load_chat(chat_id)

            if loaded:
                st.session_state.messages = loaded["messages"]
                st.session_state.chat_id = chat_id
                st.rerun()

    if st.button("➕ New Chat"):
        if st.session_state.messages:
            chat_manager.save_chat(
                st.session_state.chat_id,
                st.session_state.messages
            )

        st.session_state.chat_id = str(uuid.uuid4())
        st.session_state.messages = []
        st.rerun()


# Main interface
tab1, tab2, tab3 = st.tabs([
    "💬 Chat with PDF",
    "📝 Summarize",
    "🎓 Exam Answers"
])


# Chat tab
with tab1:
    st.subheader("Ask questions about your documents")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask something about your documents...")

    if question:
        if st.session_state.vector_db is None:
            st.warning("Please upload and process documents first.")
        else:
            st.session_state.messages.append({
                "role": "user",
                "content": question
            })

            with st.chat_message("user"):
                st.markdown(question)

            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    rag = RAGEngine(st.session_state.vector_db)
                    result = rag.ask_question(question)

                    answer = result["answer"]

                    st.markdown(answer)

                    st.markdown("**Sources:**")

                    for source in result["sources"]:
                        st.caption(
                            f"{source['source']} | Page: {source['page']}"
                        )

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

            chat_manager.save_chat(
                st.session_state.chat_id,
                st.session_state.messages
            )


# Summary tab
with tab2:
    st.subheader("Document Summarizer")

    if st.button("Generate Short Summary"):
        if not st.session_state.documents:
            st.warning("Please process documents first.")
        else:
            with st.spinner("Generating summary..."):
                summarizer = DocumentSummarizer()
                summary = summarizer.summarize(
                    st.session_state.documents,
                    summary_type="short"
                )
                st.markdown(summary)

    if st.button("Generate Detailed Summary"):
        if not st.session_state.documents:
            st.warning("Please process documents first.")
        else:
            with st.spinner("Generating detailed summary..."):
                summarizer = DocumentSummarizer()
                summary = summarizer.summarize(
                    st.session_state.documents,
                    summary_type="detailed"
                )
                st.markdown(summary)


# Exam answer tab
with tab3:
    st.subheader("7–8 Mark Exam Answer Generator")

    exam_question = st.text_area(
        "Enter your exam question:",
        placeholder="Explain Machine Learning and its applications."
    )

    if st.button("Generate Exam Answer"):
        if not exam_question.strip():
            st.warning("Please enter a question.")
        else:
            with st.spinner("Preparing your exam answer..."):
                generator = ExamAnswerGenerator()

                answer = generator.generate_answer(
                    exam_question,
                    documents=st.session_state.documents
                )

                st.markdown(answer)

                st.download_button(
                    "Download Exam Answer",
                    data=answer,
                    file_name="exam_answer.txt",
                    mime="text/plain"
                )
