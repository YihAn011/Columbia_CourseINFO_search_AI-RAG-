import streamlit as st
from document_loader import CourseOfferingDocumentLoader
from vector_store import CourseVectorStore
from RAG_chain import RAGChain
import os
import asyncio 

def main():
    os.getenv("GOOGLE_API_KEY")
    st.title("Columbia Course Information Assistant")
    st.divider()

    # Load documents
    co = CourseOfferingDocumentLoader(
        spring_course_path="data/coms_spring2026.json",
        fall_course_path="data/coms_fall2026.json"
    )
    documents = co.create_documents()
    st.success(f"Loaded {len(documents)} course documents.")
    st.divider()
    # Create or load vector store
    vector_store_path = "vector_store/coms_courses_faiss"
    try:
        vector_store = CourseVectorStore.load_local(vector_store_path)
        st.success("Loaded existing vector store.")
    except FileNotFoundError:
        vector_store = CourseVectorStore()
        vector_store.create_vector_store(documents)
        vector_store.save_local(vector_store_path)
        st.success("Created and saved new vector store.")   
    st.divider()
    # Create RAG chain
    rag_chain = RAGChain(vector_store, documents)
    # User question input
    question = st.chat_input("Enter your course-related question:")
    if question:
        with st.spinner("Searching for answers..."):
            answer = asyncio.run(rag_chain.query(question))
            
        st.markdown("### Answer:")
        st.write(answer)
if __name__ == "__main__":
    main()