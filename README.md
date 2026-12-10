# Agentic Chatbot

A collection of chatbot examples built with LangGraph, LangChain, Gemini, and
Streamlit. The examples progress from basic streaming to persistent
conversations and tool use.

## Setup

From the project directory, create and activate a virtual environment and
install dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a root-level `.env` file with your Gemini API key:

```dotenv
GOOGLE_API_KEY=your-gemini-api-key
```

`Gemini_API_KEY` is also accepted. The default model is
`gemini-3.5-flash-lite`.

The tool-enabled app also uses Tavily for web search. Add the keys for any
additional tools you plan to use:

```dotenv
TAVILY_API_KEY=your-tavily-api-key
ALPHA_VANTAGE_API_KEY=your-alpha-vantage-api-key
OPENWEATHER_API_KEY=your-openweather-api-key
```

Keep `.env` private; never commit API keys.

## Run the Streamlit apps

Start the tool-enabled chatbot, with web search, calculator, stock, and weather
tools, using:

```powershell
python -m streamlit run app_tool.py
```

Other app variants:

```powershell
python -m streamlit run app_db.py       # SQLite-backed chat and saved titles
python -m streamlit run app_thread.py   # Threaded chat with in-memory checkpointing
python -m streamlit run app_simple.py   # Basic streaming chat
python -m streamlit run non_stream.py   # Basic non-streaming UI
```

The SQLite-backed apps create `chatbot.db` in the project directory. Keep this
local database out of source control; it stores conversation data.

## Other examples

- `app.py` runs a streaming example in the terminal.
- `chatbot_workflow.ipynb`, `tools_demo.ipynb`, and `Persistence.ipynb` contain
  notebook-based examples.
