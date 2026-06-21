from langchain_community.tools import DuckDuckGoSearchRun

search = DuckDuckGoSearchRun()

def search_web(query):
try:
return search.run(query)
except:
return "No results found."
