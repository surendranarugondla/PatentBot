from langchain_cohere import ChatCohere
import config

llm = ChatCohere(
    cohere_api_key=config.COHERE_API_KEY,
    model="command-r-08-2024",
    temperature=0.1
)