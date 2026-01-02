# Patent Bot - Multi-Agent Patent Search System

A sophisticated multi-agent system for patent search and analysis using LangChain, Cohere LLM, and Streamlit.

## Features

- **Multi-Agent Architecture**: Orchestrator, Text Extractor, Query Generator, Search Agent, and Ranker Agent
- **Patent Data Extraction**: Extract complete patent information using SerpAPI Google Patents API
- **Intelligent Search**: Search across Google Patents, Espacenet, and web sources
- **Smart Ranking**: Rank patents using semantic similarity, keyword overlap, and CPC code matching
- **Interactive UI**: Clean Streamlit interface for easy interaction

## Architecture

```
User Input → Orchestrator Agent → [Text Extractor Agent] → Query Generator Agent → Search Agent → Ranker Agent → Results
```

### Agents

1. **Orchestrator Agent**: Determines workflow based on input type (patent number vs text summary)
2. **Text Extractor Agent**: Extracts patent data from patent numbers using SerpAPI
3. **Query Generator Agent**: Generates keywords, CPC codes, and search queries
4. **Search Agent**: Searches multiple patent databases and web sources
5. **Ranker Agent**: Ranks results using multiple similarity metrics

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Pat_bot
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
# Copy .env file and add your API keys
cp .env.example .env
```

4. Add your API keys to `.env`:
```
COHERE_API_KEY=your_cohere_api_key
TAVILY_API_KEY=your_tavily_api_key
SERPAPI_KEY=your_serpapi_key
```

## Usage

### Running the Streamlit App

```bash
streamlit run app.py
```

### Using the Patent Bot Programmatically

```python
from patent_bot import PatentBot

# Initialize the bot
bot = PatentBot()

# Search by patent number
results = bot.process_request("US10123456B2")

# Search by technology description
results = bot.process_request("Machine learning algorithm for image recognition")

print(results)
```

## API Keys Required

1. **Cohere API Key**: For LLM processing and embeddings
   - Get from: https://cohere.ai/
   
2. **Tavily API Key**: For web search capabilities
   - Get from: https://tavily.com/
   
3. **SerpAPI Key**: For Google Patents data extraction
   - Get from: https://serpapi.com/

## Input Types

### Patent Numbers
Supported formats:
- US patents: `US1234567B2`
- European patents: `EP123456A1`
- WIPO patents: `WO2023/123456A1`
- Chinese patents: `CN123456789A`
- Japanese patents: `JP1234567890A`

### Technology Descriptions
Any text describing a technology, invention, or patent concept.

## Output

The system returns:
- **Top 5 Similar Patents**: Highest ranked results
- **Detailed Analysis**: Similarity scores, matching keywords, CPC codes
- **Query Information**: Generated keywords and search strings
- **Ranking Explanation**: How results were scored

## Project Structure

```
Pat_bot/
├── agents/
│   ├── __init__.py
│   ├── base_agent.py
│   ├── orchestrator_agent.py
│   ├── text_extractor_agent.py
│   ├── query_generator_agent.py
│   ├── search_agent.py
│   └── ranker_agent.py
├── app.py
├── patent_bot.py
├── config.py
├── requirements.txt
├── .env
└── README.md
```

## Configuration

Modify `config.py` to adjust:
- Agent parameters (temperature, max_tokens)
- Patent number patterns
- API endpoints

## Troubleshooting

1. **API Key Issues**: Ensure all API keys are valid and have sufficient credits
2. **Patent Not Found**: Some patents may not be available in the databases
3. **Rate Limits**: APIs may have rate limits; add delays if needed
4. **Network Issues**: Check internet connection for API calls

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review API documentation
3. Create an issue in the repository