# Columbia Course RAG Assistant

A simple RAG (Retrieval-Augmented Generation) chatbot that helps students find information about Columbia University Computer Science courses.

## Features

- 🔍 Search course information using natural language
- 📚 Covers Spring 2026 & Fall 2026 COMS courses
- 🤖 Powered by Google Gemini AI
- ⚡ Fast vector search with FAISS

## Quick Start

### 1. Install dependencies

```bash
pip install streamlit langchain langchain-google-genai langchain-community faiss-cpu beautifulsoup4 requests
```

### 2. Set up your API key

Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey), then:

```bash
export GOOGLE_API_KEY="your-api-key-here"
```

### 3. Run the app

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Project Structure

```
├── app.py                 # Streamlit web interface
├── document_loader.py     # Loads course data into documents
├── vector_store.py        # FAISS vector store for similarity search
├── RAG_chain.py           # RAG pipeline with Gemini
├── html_to_json.py        # Scraper for Columbia course catalog
└── data/
    ├── coms_spring2026.json
    └── coms_fall2026.json
```

## Example Questions

- "Who teaches Natural Language Processing?"
- "What time is COMS W4995?"
- "How many sections does Machine Learning have?"
- "What courses are about security?"

## Data Source

Course data is scraped from [Columbia Directory of Classes](https://doc.sis.columbia.edu/).

## License

MIT
