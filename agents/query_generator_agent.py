from models.llm_model import llm
from prompts.query_generator_prompt import QUERY_GENERATION_PROMPT

class QueryGeneratorAgent:
    def invoke(self, input_data):
        text = input_data["input"]
        prompt = QUERY_GENERATION_PROMPT.format(text=text)
        response = llm.invoke(prompt)
        return {"output": response.content}

query_generator_agent = QueryGeneratorAgent()