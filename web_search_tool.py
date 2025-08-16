# tools/web_search_tool.py

from duckduckgo_search import ddg

def perform_web_search(query: str) -> str:
    print("[WebSearchTool] Searching web using DuckDuckGo...")
    results = ddg(query, max_results=3)
    if not results:
        return "No results found."

    formatted = "\n\n".join([f"Title: {r['title']}\nLink: {r['href']}\nSnippet: {r['body']}" for r in results])
    return f"Top search results:\n\n{formatted}"
