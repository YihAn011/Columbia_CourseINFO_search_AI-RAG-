import json
import os
from datetime import datetime
from typing import Any, Dict, List, Optional

from langchain_core.documents import Document
class CourseOfferingDocumentLoader:
    def __init__(self, spring_course_path: str, fall_course_path: Optional[str] = None):
        self.spring_course_path = spring_course_path
        self.fall_course_path = fall_course_path
        
    def _load_courses(self):
        if not os.path.exists(self.spring_course_path):
            raise FileNotFoundError(f"Spring course file not found: {self.spring_course_path}")
        if not os.path.exists(self.fall_course_path):
            raise FileNotFoundError(f"Fall course file not found: {self.fall_course_path}")

        with open(self.spring_course_path, "r", encoding = "utf-8") as f:
            data1 = json.load(f)

        with open(self.fall_course_path, "r", encoding = "utf-8") as f:
            data2 = json.load(f)

        if isinstance(data1, list) and isinstance(data2, list):
            return data1, data2
        else:
            raise ValueError("Course data should be a list of courses.")


    def create_documents(self) -> List[Document]:
        """
        Create LangChain Documents from columbia course (fall and spring).

        Returns:
            List[Document]: List of preprocessed documents for RAG system
        """

        spring_courses, fall_courses = self._load_courses()

        docs = []
        for course in spring_courses:
            course_code = course.get("course_code", "Unknown Course")
            course_title = course.get("title", "")
            sections = course.get("sections",[])

            for section in sections:
                page_content = f"""Course: {course_code} - {course_title}
                Section: {section.get("section","")}
                Instructor: {section.get("instructor","")}
                Schedule: {section.get("schedule","")}
                Location: {section.get("location","")}
                Points: {section.get("points","")}
                Enrollment: {section.get("enrollment","")}
                """.strip()

                metadata = {
                    "course_code": course_code,
                    "course_title": course_title,
                    "section": section.get("section"),
                    "call_number": section.get("call_number"),
                    "instructor": section.get("instructor"),
                    "schedule": section.get("schedule"),
                    "location": section.get("location"),
                    "points": section.get("points"),
                }

                docs.append(Document(page_content=page_content, metadata=metadata))
        for course in spring_courses:
            course_code = course.get("course_code", "Unknown Course")
            course_title = course.get("title", "")
            sections = course.get("sections",[])

            for section in sections:
                page_content = f"""Course: {course_code} - {course_title}
                Section: {section.get("section","")}
                Instructor: {section.get("instructor","")}
                Points: {section.get("points","")}
                Enrollment: {section.get("enrollment","")}
                """.strip()

                metadata = {
                    "course_code": course_code,
                    "course_title": course_title,
                    "section": section.get("section"),
                    "call_number": section.get("call_number"),
                    "instructor": section.get("instructor"),
                    "points": section.get("points"),
                }
                docs.append(Document(page_content=page_content, metadata=metadata))
        return docs
    




