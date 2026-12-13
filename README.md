# Agentic Chatbot

A set of chatbot examples built with LangGraph, LangChain, Gemini, and
Streamlit. The project includes basic chat, tool use, persistent conversations,
PDF retrieval, and human-in-the-loop tool approval.

## Setup

Use Python 3.10 or later. From the project directory, create a virtual
environment and install the dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a root-level `.env` file and add your Gemini API key:

```dotenv
GOOGLE_API_KEY=your-gemini-api-key
```

`Gemini_API_KEY` is also accepted. The default chat model is
`gemini-3.5-flash-lite`.

Add credentials for the tools you plan to use:

```dotenv
TAVILY_API_KEY=your-tavily-api-key
ALPHA_VANTAGE_API_KEY=your-alpha-vantage-api-key
OPENWEATHER_API_KEY=your-openweather-api-key
```

Keep `.env` private; never commit API keys.

## Run the Streamlit apps

Run commands from the project directory:

```powershell
python -m streamlit run app_tool.py
```

Available app variants:

| Command | Description |
| --- | --- |
| `python -m streamlit run app_tool.py` | Chat with web search, calculator, stock, and weather tools. |
| `python -m streamlit run app_rag.py` | Upload a PDF and chat with its indexed content. |
| `python -m streamlit run app_hitl.py` | Chat with tools that can pause for human approval; also supports PDF retrieval. |
| `python -m streamlit run app_db.py` | Chat with SQLite-backed conversation history and saved titles. |
| `python -m streamlit run app_thread.py` | Chat with threaded, in-memory checkpointing. |
| `python -m streamlit run app_simple.py` | Basic streaming chat. |
| `python -m streamlit run non_stream.py` | Basic non-streaming chat. |

`app.py`, `chatbot_with_hitl.py`, and `chatbot_without_hitl.py` are
terminal-based examples; run them with `python app.py`,
`python chatbot_with_hitl.py`, and `python chatbot_without_hitl.py`,
respectively.

The SQLite-backed apps store conversation data in the local `chatbot.db`
file. PDF apps save a local FAISS index in `faiss_db/`. These are local data
and are excluded from Git. The RAG notebook expects a PDF at
`notebooks/my_paper.pdf`; provide your own document before running it.

## Notebooks

Jupyter examples are in [`notebooks/`](notebooks/):

- `chatbot_workflow.ipynb` — LangGraph chatbot workflow
- `tools_demo.ipynb` — tool-calling examples
- `Persistence.ipynb` — conversation persistence
- `HITL_demo.ipynb` — human-in-the-loop workflow
- `rag_demo.ipynb` — PDF retrieval-augmented generation
