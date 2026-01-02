from agents.text_extractor_agent import text_extractor_agent
from agents.query_generator_agent import query_generator_agent
from agents.search_agent import search_agent
from agents.ranker_agent import ranker_agent
from utils.patent_utils import is_patent_number, format_results
import json
import re

class PatentOrchestrator:
    def __init__(self):
        self.text_extractor = text_extractor_agent
        self.query_generator = query_generator_agent
        self.search_agent = search_agent
        self.ranker = ranker_agent
    
    def process_request(self, user_input: str) -> str:
        try:
            if is_patent_number(user_input):
                return self._process_patent_number(user_input)
            else:
                return self._process_text_description(user_input)
        except Exception as e:
            return f"Error processing request: {str(e)}"
    
    def _process_patent_number(self, patent_number: str) -> str:
        try:
            # Step 1: Extract patent data from Google Patents
            print(f"Step 1: Extracting patent data for {patent_number}")
            patent_result = self.text_extractor.invoke({"input": patent_number})
            patent_data_str = patent_result["output"]
            
            # Check if extraction was successful
            if "error" in patent_data_str.lower() or "not found" in patent_data_str.lower():
                return f"❌ Could not extract patent data for {patent_number}. Please check the patent number or try again."
            
            print(f"Step 2: Generating search queries from patent data")
            # Step 2: Generate queries from extracted patent text
            query_result = self.query_generator.invoke({"input": patent_data_str})
            query_data = query_result["output"]
            
            # Extract keywords and search query
            keywords = self._extract_keywords(query_data)
            search_query = self._extract_query(query_data)
            
            print(f"Step 3: Searching for similar patents using keywords: {keywords[:5]}")
            # Step 3: Search for similar patents (exclude original patent)
            search_input = f"{search_query}|{','.join(keywords)}|{patent_number}"
            search_result = self.search_agent.invoke({"input": search_input})
            
            print(f"Step 4: Ranking search results")
            # Step 4: Rank the search results
            patents_data = self._extract_patents_from_search(search_result["output"])
            
            # Use original patent text for ranking comparison
            original_patent_text = self._extract_patent_text(patent_data_str)
            rank_input = f"{original_patent_text}|||{patents_data}"
            rank_result = self.ranker.invoke({"input": rank_input})
            
            return self._format_final_result(rank_result["output"])
            
        except Exception as e:
            return f"Error in patent number workflow: {str(e)}"
    
    def _process_text_description(self, text: str) -> str:
        # Generate queries
        query_result = self.query_generator.invoke({"input": text})
        query_data = query_result["output"]
        
        # Extract keywords and query
        keywords = self._extract_keywords(query_data)
        search_query = self._extract_query(query_data)
        
        # Search patents
        search_input = f"{search_query}|{','.join(keywords)}"
        search_result = self.search_agent.invoke({"input": search_input})
        
        # Rank results
        patents_data = self._extract_patents_from_search(search_result["output"])
        rank_input = f"{text}|||{patents_data}"
        rank_result = self.ranker.invoke({"input": rank_input})
        
        return self._format_final_result(rank_result["output"])
    
    def _extract_keywords(self, text: str) -> list:
        # Extract keywords from LLM response
        match = re.search(r'Keywords:\s*\[(.*?)\]', text)
        if match:
            keywords = [k.strip().strip("'\"") for k in match.group(1).split(",")]
            return [k for k in keywords if k and len(k) > 2][:15]
        
        # Fallback: extract any technical terms from patent data
        words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())
        # Filter out common words and keep technical terms
        common_words = {'patent', 'method', 'system', 'device', 'apparatus', 'invention', 'embodiment', 'example', 'figure', 'description'}
        tech_words = [w for w in words if w not in common_words and len(w) > 3]
        return list(set(tech_words))[:15] if tech_words else ["technology", "system", "method"]
    
    def _extract_query(self, text: str) -> str:
        # Extract query from LLM response
        match = re.search(r'Query:\s*\[(.*?)\]', text)
        if match:
            return match.group(1).strip().strip("'\"")
        
        # Fallback: create query from any technical terms found
        words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())
        common_words = {'patent', 'method', 'system', 'device', 'apparatus', 'invention'}
        tech_words = [w for w in words if w not in common_words][:6]
        return " ".join(tech_words) if tech_words else "technology patent"
    
    def _extract_patents_from_search(self, text: str) -> str:
        # Extract patents list from search result
        try:
            start = text.find("'results':")
            if start != -1:
                # Find the results array
                results_start = text.find("[", start)
                if results_start != -1:
                    bracket_count = 0
                    end = results_start
                    for i, char in enumerate(text[results_start:]):
                        if char == "[":
                            bracket_count += 1
                        elif char == "]":
                            bracket_count -= 1
                            if bracket_count == 0:
                                end = results_start + i + 1
                                break
                    return text[results_start:end]
        except:
            pass
        return "[]"
    
    def _extract_patent_text(self, patent_data: str) -> str:
        """Extract the main patent text for comparison"""
        try:
            # Look for full_text or combine title + abstract + description
            if "'full_text':" in patent_data:
                start = patent_data.find("'full_text': '")
                if start != -1:
                    start += len("'full_text': '")
                    end = patent_data.find("'", start)
                    if end != -1:
                        return patent_data[start:end]
            
            # Fallback: extract title and abstract
            title = ""
            abstract = ""
            
            if "'title':" in patent_data:
                title_start = patent_data.find("'title': '")
                if title_start != -1:
                    title_start += len("'title': '")
                    title_end = patent_data.find("'", title_start)
                    if title_end != -1:
                        title = patent_data[title_start:title_end]
            
            if "'abstract':" in patent_data:
                abstract_start = patent_data.find("'abstract': '")
                if abstract_start != -1:
                    abstract_start += len("'abstract': '")
                    abstract_end = patent_data.find("'", abstract_start)
                    if abstract_end != -1:
                        abstract = patent_data[abstract_start:abstract_end]
            
            return f"{title} {abstract}"
        except:
            return patent_data[:500]  # Fallback to first 500 chars
    
    def _format_final_result(self, result: str) -> str:
        try:
            # Extract and format top patents
            if "'top_5':" in result:
                import re
                # Extract patent titles and scores
                titles = re.findall(r"'title': '([^']+)'", result)
                scores = re.findall(r"'score': ([0-9.]+)", result)
                urls = re.findall(r"'url': '([^']+)'", result)
                
                formatted = "## 🔍 Top Similar Patents Found\n\n"
                for i, (title, score, url) in enumerate(zip(titles[:5], scores[:5], urls[:5]), 1):
                    formatted += f"**{i}. {title[:80]}...**\n"
                    formatted += f"📊 Similarity Score: {score}%\n"
                    formatted += f"🔗 [View Patent]({url})\n\n"
                
                return formatted
            return result
        except:
            return result

orchestrator = PatentOrchestrator()