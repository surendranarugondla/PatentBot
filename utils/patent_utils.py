import config

def is_patent_number(text: str) -> bool:
    text = text.strip().upper()
    return any(pattern.match(text) for pattern in config.PATENT_PATTERNS)

def format_results(results: dict) -> str:
    if not results or not results.get("top_5"):
        return "No similar patents found."
    
    output = "## Top Similar Patents\n\n"
    for i, patent in enumerate(results["top_5"], 1):
        output += f"**{i}. {patent.get('title', 'No title')}**\n"
        output += f"Patent: {patent.get('patent_number', 'N/A')}\n"
        output += f"Score: {patent.get('score', 0)}%\n"
        if patent.get('abstract'):
            output += f"Abstract: {patent['abstract'][:200]}...\n"
        output += f"URL: {patent.get('url', 'N/A')}\n\n"
    
    return output