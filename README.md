# SearchPilot AI

A tool-calling AI agent that searches the web to answer questions with up-to-date information.

## Features

- Real-time web search using Tavily
- LLM responses powered by Groq (`openai/gpt-oss-120b`)
- The agent decides on its own when to search
- Conversation memory for follow-up questions
- Mentions source links when it uses search

## Tech Stack

Python, LangChain, LangGraph, Groq, Tavily Search, Jupyter Notebook

## How It Works

1. You ask a question.
2. The LLM decides whether it needs a web search.
3. If it does, it calls Tavily and reads the results.
4. It writes the final answer and remembers the conversation.

## Setup

Requires Python 3.11 or later.

1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/searchpilot-ai.git
cd searchpilot-ai
```

2. Create and activate a virtual environment (Windows)

```bash
python -m venv env
env\Scripts\activate
```

3. Install the dependencies

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project folder

```
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

5. Open `notebooks/search_pilot.ipynb` in VS Code, select the `env` kernel and run the cells.

## Example Questions

- What is today's top news in India?
- What is the latest version of Python?
- Explain tool calling in simple words.

## Future Improvements

- Streamlit web interface
- More tools, such as weather and stock prices
- Streaming responses

## Author

Jayant Majumdar
