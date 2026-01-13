import os
from typing import List, Optional, Set
import json

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from document_loader import CourseOfferingDocumentLoader
from vector_store import CourseVectorStore
from langchain_google_genai import ChatGoogleGenerativeAI


class RAGChain:
    def __init__(self, vector_store: CourseVectorStore, documents):
        self.chain = self._create_chain()
        self.vector_store = vector_store
        self.docs = documents
    def _create_chain(self):
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an expert assitant that helps students find course information at Columbia University."),
            ("user", "Context: {context}\n\n Question: {question}\n")
        ])
        api_key = os.getenv("GOOGLE_API_KEY")
        llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash",api_key=api_key)

        return prompt | llm | StrOutputParser()
    
    def _looks_like_specific_question(self, question):
        q = question.lower()
        keywords = [
            "who",
            "instructor",
            "teacher",
            "taught by",
            "where",
            "location",
            "room",
            "building",
            "address",
            "when",
            "what time",
            "time",
            "schedule",
            "how many points",
            "how many credits",
            "credits",
            "points",
            "course code",
            "course name",
            "course title",
            "section",
            "sections",

        ]
        return any(k in q for k in keywords)
    def _process_specific_question(self, question):
        q = question.lower()
        results = []

        for d in self.docs:
            for key, value in d.metadata.items():
                if not value:
                    continue
                if isinstance(value, str) and value.lower() in q:
                    results.append(d)

        return results
    async def query(self, question):
        if self._looks_like_specific_question(question):
            relvent_docs = self._process_specific_question(question)

        else:
            relvent_docs = await self.vector_store.similarity_search(question, k=5)

        context_parts = []
        for d in relvent_docs:
            context_parts.append(d.page_content)

        context = "\n\n".join(context_parts) if context_parts else "N/A"

        return self.chain.invoke({
            "context": context,
            "question": question
        })
            