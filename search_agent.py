from agents import Agent

from free_search_tool import serper_search
from models import search_model, search_model_settings


INSTRUCTIONS = """
You are a research assistant. Given a search term, you search the web for that term and 
produce a concise summary of the results. The summary must 2-3 paragraphs and less than 300 words.
Capture the main points and be succinct. Reply only with the summary.
"""

tools = [serper_search]

search_agent = Agent(
    name="Search Agent", 
    instructions=INSTRUCTIONS, 
    tools=tools, 
    model=search_model, 
    model_settings=search_model_settings
)