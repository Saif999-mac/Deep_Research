import os
import requests
from agents import function_tool

# Try to get Serper API key from environment
SERPER_API_KEY = os.getenv("SERPER_API_KEY")

@function_tool
def serper_search(query: str) -> str:
    """
    Perform web search using Serper API (Google search results) and return formatted results.
    
    Args:
        query: Search query string
        
    Returns:
        Formatted string with search results
    """
    if not SERPER_API_KEY:
        return "ERROR: SERPER_API_KEY not set. Get a free API key from https://serper.dev (2,500 free searches/month)"
    
    url = "https://google.serper.dev/search"
    payload = {
        "q": query,
        "num": 10
    }
    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # Format results for the agent
        formatted_results = f"Search results for: {query}\n\n"
        
        if "organic" in data:
            for i, item in enumerate(data["organic"][:5], 1):
                title = item.get("title", "")
                snippet = item.get("snippet", "")
                link = item.get("link", "")
                formatted_results += f"{i}. **{title}**\n"
                formatted_results += f"   {snippet}\n"
                formatted_results += f"   Source: {link}\n\n"
        
        if "knowledgeGraph" in data:
            kg = data["knowledgeGraph"]
            formatted_results += f"\n**Key Information:**\n"
            if "description" in kg:
                formatted_results += f"{kg['description']}\n"
        
        return formatted_results if formatted_results.strip() != f"Search results for: {query}" else "No results found"
        
    except Exception as e:
        return f"Search failed: {str(e)}"