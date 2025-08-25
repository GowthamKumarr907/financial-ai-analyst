# 🚀 Quick Start Guide

Get your Financial AI Analyst up and running in 5 minutes!

## ⚡ Quick Setup

### 1. Run the Setup Script
```bash
python setup.py
```

This will:
- ✅ Check Python version
- ✅ Install all dependencies
- ✅ Create a `.env` file template
- ✅ Validate your environment

### 2. Add Your API Keys
Edit the `.env` file and add your actual API keys:
```env
OPENAI_API_KEY=sk-your-actual-openai-key
PHI_API_KEY=your-actual-phi-key
GROQ_API_KEY=gsk-your-actual-groq-key
```

**Get API Keys:**
- **OpenAI**: [platform.openai.com](https://platform.openai.com/api-keys)
- **Phi**: [phidata.com](https://phidata.com)
- **Groq**: [console.groq.com](https://console.groq.com)

### 3. Run the Application

**Option A: Interactive Command Line**
```bash
python financial_agent_improved.py
```

**Option B: Web Interface**
```bash
python playground.py
```
Then open: http://localhost:8000

## 🎯 Try These Queries

- "What's the current stock price of AAPL?"
- "Get analyst recommendations for NVDA"
- "Find latest news about Tesla"
- "Compare fundamentals of MSFT and GOOGL"

## 🆘 Need Help?

- **README.md** - Complete documentation
- **setup.py** - Automated setup and troubleshooting
- **config.py** - Configuration options

## 🚨 Common Issues

| Issue | Solution |
|-------|----------|
| "API key not found" | Check your `.env` file |
| "Model not available" | Verify your Groq API key |
| "Port already in use" | Change PORT in `.env` |
| "Import errors" | Run `python setup.py` again |

## 🔧 Advanced Configuration

See `config.py` for:
- Custom agent instructions
- Server settings
- Model configurations
- Error handling options
