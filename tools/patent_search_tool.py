import requests
from tavily import TavilyClient
import config

tavily_client = TavilyClient(api_key=config.TAVILY_API_KEY)

def search_patents(query: str, keywords: list, exclude_patent: str = None) -> dict:
    results = []
    
    # Only use real patent search results - no mock data
    
    # Google Patents search (if API key available)
    if config.SERPAPI_KEY and config.SERPAPI_KEY != "your_serpapi_key_here":
        try:
            response = requests.get("https://serpapi.com/search", params={
                "engine": "google_patents",
                "q": query,
                "api_key": config.SERPAPI_KEY,
                "num": 10
            }, timeout=30)
            
            data = response.json()
            for result in data.get("organic_results", [])[:10]:
                patent_id = result.get("patent_id", "")
                # Skip if this is the original patent
                if exclude_patent and patent_id == exclude_patent:
                    continue
                    
                results.append({
                    "patent_number": patent_id,
                    "title": result.get("title", ""),
                    "abstract": result.get("snippet", ""),
                    "url": result.get("link", ""),
                    "source": "Google Patents"
                })
        except:
            pass
    
    # Web search
    try:
        web_results = tavily_client.search(
            query=f"patent {' '.join(keywords[:3])}",
            max_results=3
        )
        for result in web_results.get("results", []):
            results.append({
                "patent_number": "WEB",
                "title": result.get("title", ""),
                "abstract": result.get("content", "")[:300],
                "url": result.get("url", ""),
                "source": "Web"
            })
    except:
        pass
    
    return {"results": results}