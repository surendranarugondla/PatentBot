import os
import re
from dotenv import load_dotenv

load_dotenv()

COHERE_API_KEY = os.getenv("COHERE_API_KEY", "CXamwUVtacdP0PLpurgocUyINAoJV4hWtspTLybb")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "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")
SERPAPI_KEY = os.getenv("SERPAPI_KEY")

PATENT_PATTERNS = [
    re.compile(r'^US\d{7,8}[A-Z]\d?$', re.I),
    re.compile(r'^EP\d{7}[A-Z]\d?$', re.I),
    re.compile(r'^WO\d{4}/\d{6}[A-Z]\d?$', re.I),
    re.compile(r'^CN\d{9}[A-Z]?$', re.I),
    re.compile(r'^JP\d{7,10}[A-Z]?$', re.I)
]