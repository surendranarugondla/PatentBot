import requests
import config

def extract_patent_data(patent_number: str) -> dict:
    try:
        response = requests.get("https://serpapi.com/search", params={
            "engine": "google_patents",
            "patent_id": patent_number,
            "api_key": config.SERPAPI_KEY
        }, timeout=30)
        
        data = response.json()
        if "error" in data:
            return {"status": "error", "error": data["error"]}
        
        patent = data.get("patent_result", {})
        return {
            "patent_number": patent_number,
            "title": patent.get("title", ""),
            "abstract": patent.get("abstract", ""),
            "description": patent.get("description", ""),
            "inventors": [i.get("name", "") for i in patent.get("inventors", [])],
            "assignee": patent.get("assignee", {}).get("name", ""),
            "cpc_codes": [c.get("code", "") for c in patent.get("cpc_codes", [])],
            "full_text": f"{patent.get('title', '')} {patent.get('abstract', '')} {patent.get('description', '')}",
            "status": "success"
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}