# PDF AI Chatbot

An AI-powered document chatbot built using **Python, Streamlit, Google Gemini API, RAG, and FAISS**. The application allows users to upload PDF, DOCX, and TXT documents, ask questions about their content, generate summaries, and create structured exam answers.

## Features

- **Multiple Document Upload:** Upload PDF, DOCX, and TXT files.
- **AI Chat with Documents:** Ask questions and receive answers based on uploaded document content.
- **RAG-Based Question Answering:** Uses Retrieval-Augmented Generation to retrieve relevant document information before generating answers.
- **Document Summarization:** Generate short and detailed summaries.
- **Exam Answer Generation:** Generate structured answers suitable for 7–8 mark questions.
- **Semantic Search:** Find relevant document content using Gemini embeddings and FAISS.
- **Source References:** Display relevant source information with answers.
- **Chat History:** Save, view, and manage previous conversations.
- **Download Answers:** Download generated exam answers.
- **Interactive Interface:** Simple and user-friendly Streamlit interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | Web application interface |
| Google Gemini API | AI responses and text generation |
| Gemini Embeddings | Text vector generation |
| FAISS | Vector database and similarity search |
| PyMuPDF | PDF text extraction |
| python-docx | DOCX text extraction |
| NumPy | Numerical operations |
| python-dotenv | Environment variable management |

## Project Architecture

The application follows a Retrieval-Augmented Generation (RAG) workflow:

1. User uploads documents.
2. The system extracts text from the documents.
3. Extracted text is divided into smaller chunks.
4. Gemini generates embeddings for the text chunks.
5. FAISS stores the embeddings for similarity search.
6. User submits a question.
7. FAISS retrieves the most relevant document chunks.
8. Retrieved context is sent to the Gemini API.
9. Gemini generates an answer based on the retrieved content.
10. The answer is displayed in the Streamlit interface.

## Project Structure

```text
PDF_AI_Chatbot/
│
├── src/
│   ├── __init__.py
│   ├── document_processor.py
│   ├── text_splitter.py
│   ├── embedding_manager.py
│   ├── vector_database.py
│   ├── rag_engine.py
│   ├── chat_manager.py
│   ├── summarizer.py
│   ├── exam_answer.py
│   └── utils.py
│
├── data/
├── uploads/
├── vector_store/
├── chat_history/
├── assets/
│   └── style.css
├── tests/
│
├── app.py
├── config.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd PDF_AI_Chatbot
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.env` file in the root project directory.

Add your Google Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

**Important:** Never upload your actual `.env` file or API key to GitHub.

### 5. Run the Application

Execute the following command:

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## Application Modules

### 1. Document Processor
Extracts text and page information from PDF, DOCX, and TXT documents.

### 2. Text Splitter
Divides extracted document content into smaller overlapping chunks for efficient retrieval.

### 3. Embedding Manager
Uses the Gemini embedding model to convert text chunks into numerical vectors.

### 4. Vector Database
Uses FAISS to store and search document embeddings based on similarity.

### 5. RAG Engine
Retrieves relevant document chunks and generates context-based answers using Gemini.

### 6. Document Summarizer
Generates short and detailed summaries of uploaded documents.

### 7. Exam Answer Generator
Creates structured exam answers with headings, explanations, examples, and conclusions.

### 8. Chat Manager
Saves and manages previous chat conversations.

## Testing

Individual project modules can be tested using the following commands:

```bash
python test_gemini.py
python test_document_processor.py
python test_text_splitter.py
python test_embedding.py
python test_vector_database.py
python test_rag_engine.py
python test_summarizer.py
python test_exam_answer.py
python test_chat_manager.py
```

## Requirements

- Python 3.10 or above (Python 3.12 is suitable).
- Google Gemini API key.
- Internet connection for Gemini API access.
- Required Python packages listed in `requirements.txt`.

## Future Enhancements

- Support for additional document formats.
- Improved document retrieval and answer accuracy.
- Export summaries and chat conversations.
- User authentication and account management.
- Cloud deployment.
- Enhanced document visualization and analytics.

## Author

**Developed as an AI-powered document question-answering project using Retrieval-Augmented Generation (RAG).**

## License

This project is available for educational and learning purposes.