"""
Configuration file for Financial AI Analyst
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
PHI_API_KEY = os.getenv("PHI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Model Configuration
GROQ_MODEL_ID = "llama3-groq-70b-8192-tool-use-preview"

# Server Configuration
HOST = os.getenv("HOST", "localhost")
PORT = int(os.getenv("PORT", 8000))

# Agent Instructions
WEB_SEARCH_INSTRUCTIONS = [
    "Always include sources",
    "Provide relevant and up-to-date information",
    "Focus on financial and market-related content"
]

FINANCE_AGENT_INSTRUCTIONS = [
    "Use tables to display the data",
    "Always include sources",
    "Provide clear and actionable insights",
    "Format numbers appropriately"
]

MULTI_AGENT_INSTRUCTIONS = [
    "Always include sources",
    "Use tables to display the data",
    "Combine web search and financial data insights",
    "Provide comprehensive analysis"
]

# Validation
def validate_config():
    """Validate that all required configuration is present"""
    missing_keys = []
    
    if not OPENAI_API_KEY:
        missing_keys.append("OPENAI_API_KEY")
    if not PHI_API_KEY:
        missing_keys.append("PHI_API_KEY")
    if not GROQ_API_KEY:
        missing_keys.append("GROQ_API_KEY")
    
    if missing_keys:
        raise ValueError(f"Missing required environment variables: {', '.join(missing_keys)}")
    
    return True
