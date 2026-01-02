from models.llm_model import llm
from tools.patent_extractor_tool import extract_patent_data

class TextExtractorAgent:
    def invoke(self, input_data):
        patent_number = input_data["input"]
        result = extract_patent_data(patent_number)
        return {"output": str(result)}

text_extractor_agent = TextExtractorAgent()