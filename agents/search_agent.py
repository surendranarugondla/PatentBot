from models.llm_model import llm
from tools.patent_search_tool import search_patents

class SearchAgent:
    def invoke(self, input_data):
        query_and_keywords = input_data["input"]
        parts = query_and_keywords.split("|")
        query = parts[0].strip()
        keywords = parts[1].split(",") if len(parts) > 1 else [query]
        exclude_patent = parts[2].strip() if len(parts) > 2 else None
        
        result = search_patents(query, keywords, exclude_patent)
        return {"output": str(result)}

search_agent = SearchAgent()