"""
Financial AI Agent with better error handling and configuration
"""
import sys
from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.yfinance import YFinanceTools
from phi.tools.duckduckgo import DuckDuckGo
import openai

from config import (
    OPENAI_API_KEY, 
    PHI_API_KEY, 
    GROQ_API_KEY, 
    GROQ_MODEL_ID,
    WEB_SEARCH_INSTRUCTIONS,
    FINANCE_AGENT_INSTRUCTIONS,
    MULTI_AGENT_INSTRUCTIONS,
    validate_config
)

def setup_openai():
    """Setup OpenAI API key"""
    if OPENAI_API_KEY:
        openai.api_key = OPENAI_API_KEY
    else:
        print("Warning: OPENAI_API_KEY not set. OpenAI features will be limited.")

def create_agents():
    """Create and configure the AI agents"""
    try:
        # Web search agent
        web_search_agent = Agent(
            name="Web Search Agent",
            role="Search the web for financial information",
            model=Groq(id=GROQ_MODEL_ID),
            tools=[DuckDuckGo()],
            instructions=WEB_SEARCH_INSTRUCTIONS,
            show_tools_calls=True,
            markdown=True,
        )

        # Financial agent
        finance_agent = Agent(
            name="Finance AI Agent",
            model=Groq(id=GROQ_MODEL_ID),
            tools=[
                YFinanceTools(
                    stock_price=True, 
                    analyst_recommendations=True, 
                    stock_fundamentals=True,
                    company_news=True
                ),
            ],
            instructions=FINANCE_AGENT_INSTRUCTIONS,
            show_tool_calls=True,
            markdown=True,
        )

        # Multi-AI agent
        multi_ai_agent = Agent(
            team=[web_search_agent, finance_agent],
            instructions=MULTI_AGENT_INSTRUCTIONS,
            show_tool_calls=True,
            markdown=True,
        )

        return web_search_agent, finance_agent, multi_ai_agent

    except Exception as e:
        print(f"Error creating agents: {e}")
        sys.exit(1)

def main():
    """Main function to run the financial agent"""
    try:
        # Validate configuration
        print("Validating configuration...")
        validate_config()
        print("✓ Configuration validated successfully")

        # Setup OpenAI
        setup_openai()

        # Create agents
        print("Creating AI agents...")
        web_search_agent, finance_agent, multi_ai_agent = create_agents()
        print("✓ Agents created successfully")

        # Get user input
        print("\n" + "="*50)
        print("Financial AI Analyst")
        print("="*50)
        print("Enter your financial query (or 'quit' to exit):")
        
        while True:
            try:
                query = input("\nQuery: ").strip()
                
                if query.lower() in ['quit', 'exit', 'q']:
                    print("Goodbye!")
                    break
                
                if not query:
                    print("Please enter a valid query.")
                    continue

                print(f"\nAnalyzing: {query}")
                print("-" * 30)
                
                # Get response from multi-agent
                response = multi_ai_agent.run(query)
                print(response)
                
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"Error processing query: {e}")
                print("Please try again or type 'quit' to exit.")

    except ValueError as e:
        print(f"Configuration Error: {e}")
        print("Please check your .env file and ensure all required API keys are set.")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
