# agents/code_agent.py

from crewai import Agent
from crewai_tools import tool

@tool(name="Code Assistant", description="Helps answer coding questions and debug code")
def code_tool(prompt: str) -> str:
    return f"[Code Agent Response]\nAnalyzed/Generated code for: {prompt}"

code_agent = Agent(
    role="Code Helper",
    goal="Assist with programming queries and provide accurate code suggestions",
    backstory="A seasoned software developer skilled in multiple programming languages and debugging.",
    tools=[code_tool],
    verbose=True
)
