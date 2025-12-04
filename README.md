# LLM Chatbot (Flask) - Ready to run

This is a minimal LLM chatbot (Flask backend + simple HTML/JS frontend) that uses the OpenAI API.
It is packaged so you can open the folder in VS Code and run it immediately.

## Requirements
- Python 3.8+
- pip

## Install
1. Create and activate a virtual environment (recommended)
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS / Linux:
   source venv/bin/activate

2. Install dependencies:
   pip install -r requirements.txt

3. Create a `.env` file (or set environment variable) with your OpenAI API key:
   OPENAI_API_KEY=sk-...

   A sample `.env` is included as `.env.example`.

4. Run the app:
   python app.py

5. Open http://127.0.0.1:5000 in your browser.

## Notes
- The backend calls the OpenAI Chat Completion API. Replace the model in `app.py` if you prefer another model.
- If you don't have an API key, the frontend will still work but the backend returns an informative error.
- This project is intentionally minimal so you can extend it (add authentication, context memory, retrieval, embeddings, etc.)

