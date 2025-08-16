# agents/writer_agent.py

from crewai import Agent
from crewai_tools import tool

@tool(name="Writer Tool", description="Generates professional emails, reports, or other written documents")
def writer_tool(prompt: str) -> str:
    return f"[Writer Agent Response]\nGenerated content for: {prompt}"

writer_agent = Agent(
    role="Creative Writer",
    goal="Help write clear, concise, and compelling content",
    backstory="An expert in business communication and creative writing.",
    tools=[writer_tool],
    verbose=True
)
