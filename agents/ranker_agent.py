from models.llm_model import llm
from tools.patent_ranker_tool import rank_patents

class RankerAgent:
    def invoke(self, input_data):
        input_and_patents = input_data["input"]
        try:
            parts = input_and_patents.split("|||")
            user_input = parts[0].strip()
            patents_str = parts[1].strip()
            patents = eval(patents_str)  # Simple eval for demo
            
            result = rank_patents(user_input, patents)
            return {"output": str(result)}
        except Exception as e:
            return {"output": f"Error: {str(e)}"}

ranker_agent = RankerAgent()