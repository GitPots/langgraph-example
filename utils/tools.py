from langchain_community.tools.tavily_search import TavilySearchResults
#from langchain_tavily import TavilySearch
tools = [TavilySearchResults(max_results=1)]