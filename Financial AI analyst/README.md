# Financial AI Analyst

A sophisticated multi-agent AI system that combines web search capabilities with financial data analysis to provide comprehensive financial insights and market intelligence.

## 🚀 Features

- **Multi-Agent Architecture**: Web search and financial analysis agents working together
- **Real-time Financial Data**: Stock prices, analyst recommendations, fundamentals, and company news
- **Web Search Integration**: DuckDuckGo-powered web search for additional financial context
- **Interactive Web Interface**: Playground application for easy interaction
- **Markdown Output**: Clean, formatted responses with tables and structured data
- **Tool Transparency**: Visible tool calls for better understanding of AI reasoning

## 🏗️ Architecture

### Agents

1. **Web Search Agent**
   - Role: Search the web for financial information
   - Tools: DuckDuckGo search
   - Model: Groq (Llama3-70B)

2. **Finance Agent**
   - Role: Analyze financial data and market information
   - Tools: Yahoo Finance integration
   - Capabilities: Stock prices, analyst recommendations, fundamentals, company news

3. **Multi-AI Agent**
   - Orchestrates both agents for comprehensive analysis
   - Combines web search and financial data insights

## 🛠️ Technology Stack

- **Framework**: [Phi](https://github.com/phidatahq/phidata) - AI agent framework
- **AI Models**: 
  - Groq (Llama3-70B) - Primary model for analysis
  - OpenAI - Additional AI capabilities
- **Data Sources**: 
  - Yahoo Finance - Financial market data
  - DuckDuckGo - Web search
- **Web Framework**: FastAPI + Uvicorn
- **Language**: Python 3.8+

## 📋 Prerequisites

- Python 3.8 or higher
- API keys for:
  - OpenAI
  - Phi framework
  - Groq

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd financial-ai-analyst
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   Create a `.env` file in the project root:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   PHI_API_KEY=your_phi_api_key_here
   GROQ_API_KEY=your_groq_api_key_here
   ```

## 🎯 Usage

### Option 1: Interactive Web Playground

Run the interactive web interface for easy interaction:

```bash
python playground.py
```

This will start a web server (usually at `http://localhost:8000`) where you can interact with both agents through a user-friendly interface.

### Option 2: Command Line Interface

Run the financial agent directly from command line:

```bash
python financial_agent.py
```

**Note**: The current version has a hardcoded query for NVDA stock. Modify the last line in `financial_agent.py` to analyze different stocks.

## 📊 Example Queries

- "Summarize analyst recommendation and share the latest news for NVDA"
- "Get stock price and fundamentals for AAPL"
- "Find latest news about Tesla stock"
- "Compare analyst recommendations for top tech stocks"

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | OpenAI API key for additional AI capabilities | Yes |
| `PHI_API_KEY` | Phi framework API key | Yes |
| `GROQ_API_KEY` | Groq API key for Llama3 model access | Yes |

### Agent Configuration

You can modify agent behavior by editing the instructions in the agent definitions:

```python
finance_agent = Agent(
    name="Finance AI Agent",
    model=Groq(id="llama3-groq-70b-8192-tool-use-preview"),
    tools=[YFinanceTools(...)],
    instructions=["Use tables to display the data", "Always include sources"],
    show_tool_calls=True,
    markdown=True,
)
```

## 🚨 Troubleshooting

### Common Issues

1. **API Key Errors**: Ensure all required API keys are set in your `.env` file
2. **Model Access**: Verify your Groq API key has access to the Llama3 model
3. **Dependencies**: Make sure all packages are installed correctly
4. **Port Conflicts**: If port 8000 is busy, modify the playground configuration

### Error Messages

- **"Invalid API key"**: Check your `.env` file and API key validity
- **"Model not found"**: Verify Groq model ID and API access
- **"Tool not available"**: Ensure all required packages are installed

## 🔮 Future Improvements

- [ ] Add proper error handling and validation
- [ ] Implement user input validation
- [ ] Add logging and monitoring
- [ ] Create configuration file for easy customization
- [ ] Add support for more financial data sources
- [ ] Implement caching for frequently requested data
- [ ] Add authentication and user management
- [ ] Create REST API endpoints
- [ ] Add unit tests and integration tests

## 📝 License

[Add your license information here]

## 🤝 Contributing

[Add contribution guidelines here]

## 📞 Support

[Add support information here]

## 🔗 Related Links

- [Phi Framework Documentation](https://github.com/phidatahq/phidata)
- [Yahoo Finance Python](https://github.com/ranaroussi/yfinance)
- [Groq API Documentation](https://console.groq.com/docs)
- [OpenAI API Documentation](https://platform.openai.com/docs)
