# tools/rag_tool.py

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings as BaseEmbedding
from langchain_community.document_loaders import PyPDFLoader
import os

class RagRetriever:
    def __init__(self):
        self.index_path = "rag_index"

    def query(self, query_text, file_path):
        print(f"[RAGTool] Query: {query_text}")
        print(f"[RAGTool] File: {file_path}")

        # Load document
        loader = PyPDFLoader(file_path)
        pages = loader.load()

        # Split into chunks
        splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        texts = splitter.split_documents(pages)

        # Embed documents
        embeddings = HuggingFaceEmbeddings()
        vectorstore = FAISS.from_documents(texts, embeddings)

        # Perform similarity search
        result_docs = vectorstore.similarity_search(query_text)

        return "\n\n".join(doc.page_content for doc in result_docs)
