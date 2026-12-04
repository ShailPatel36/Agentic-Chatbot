# Agentic Chatbot

Temporary setup notes for the LangGraph chatbot with Gemini streaming.

## Run locally

1. Install the project dependencies:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

2. Add your Gemini API key to a root-level `.env` file:

   ```text
   Gemini_API_KEY=your-api-key
   ```

   `GOOGLE_API_KEY` is also supported. Do not commit `.env` or share its contents.

3. Start the Streamlit app:

   ```powershell
   .\.venv\Scripts\python.exe -m streamlit run non_stream.py
   ```

The app streams Gemini responses in the chat. The graph uses in-memory checkpointing, so conversation state is temporary and lasts only while the app process is running.
