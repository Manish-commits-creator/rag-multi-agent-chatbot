# agents/doc_rag_agent.py

from crewai import Agent
from crewai.tools import BaseTool
from tools.rag_tool import RagRetriever

current_file_path = None

def set_file_path(path: str):
    """Stores the document path globally for the RAG tool."""
    global current_file_path
    current_file_path = path

class DocumentQATool(BaseTool):
    name = "Document QA"
    description = "Answers questions or summarizes uploaded documents"

    def _run(self, query: str) -> str:
        if not current_file_path:
            return "No document provided. Please specify a file."
        return RagRetriever().query(query, file_path=current_file_path)

    async def _arun(self, query: str) -> str:
        return self._run(query)

document_qa_tool = DocumentQATool()

rag_agent = Agent(
    role="RAG Expert",
    goal="Summarize or answer questions from the provided document",
    backstory="An expert at using retrieval-augmented generation to understand documents deeply and accurately.",
    tools=[document_qa_tool],
    verbose=True
)
