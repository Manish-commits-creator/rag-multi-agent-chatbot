# agents/root_agent.py

import yaml
from pathlib import Path
from agents.doc_rag_agent import set_file_path  # ✅ Import setter

CONFIG_PATH = Path(__file__).parent.parent / "multi_rag_agents.yaml"

with open(CONFIG_PATH, "r") as f:
    config = yaml.safe_load(f)

agents_map = {}

# Manual imports for now since dynamic imports caused BaseTool issues
from agents.doc_rag_agent import rag_agent
from agents.writer_agent import writer_agent
from agents.code_agent import code_agent

agents_map["rag_agent"] = rag_agent
agents_map["writer_agent"] = writer_agent
agents_map["code_agent"] = code_agent

def run_query(query: str, file_path: str = None):
    print(f"[RootAgent] Query: {query}")

    if file_path:
        set_file_path(file_path)  # ✅ Inject document into the RAG tool

    if any(x in query.lower() for x in ["summarize", "answer", "based on document"]):
        return agents_map["rag_agent"].run(query)
    elif any(x in query.lower() for x in ["write", "email", "report"]):
        return agents_map["writer_agent"].run(query)
    elif any(x in query.lower() for x in ["code", "bug", "function", "python", "fix"]):
        return agents_map["code_agent"].run(query)
    else:
        return "I'm not sure how to handle that."
