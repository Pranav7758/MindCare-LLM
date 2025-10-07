# MindCare - AI Mental Health Chatbot

MindCare is a simple, calming Flask web app that uses a Large Language Model (LLM) to provide empathetic, non-clinical emotional support. It offers reflective, compassionate responses and gently encourages self-care and professional help when appropriate. If signs of severe distress are detected, MindCare highlights crisis helplines.

> Important: MindCare does not provide medical diagnosis or treatment. If you are in crisis or at risk of harm, contact local emergency services or a crisis hotline immediately.

## Features

- Empathetic AI responses powered by an LLM (e.g., `gpt-3.5-turbo`)
- Clean, calming UI with pastel colors and rounded chat bubbles
- Responsive layout optimized for desktop and mobile
- Basic safety: if distress keywords are found, helpline information is shown

## Tech Stack

- Backend: Python, Flask
- LLM API: OpenAI format (works with modern `openai` SDK)
- Frontend: HTML, CSS (no JS framework)

## Project Structure

```
MindCare-LLM/
├── app.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── requirements.txt
└── README.md
```

## Setup

1) Clone or download this repository, then open a terminal in the project folder.

2) Create a virtual environment (recommended):

```bash
python -m venv .venv
.\.venv\Scripts\activate  # Windows PowerShell
# source .venv/bin/activate # macOS/Linux
```

3) Install dependencies:

```bash
pip install -r requirements.txt
# Or minimal:
pip install flask openai google-generativeai
```

4) Choose your LLM provider via environment variables:

OpenAI (default):

```bash
$env:PROVIDER = "openai"                     # Windows PowerShell
$env:OPENAI_API_KEY = "your_openai_api_key"
# export PROVIDER="openai"                   # macOS/Linux
# export OPENAI_API_KEY="your_openai_api_key"
```

Gemini:

```bash
$env:PROVIDER = "gemini"                     # Windows PowerShell
$env:GEMINI_API_KEY = "your_gemini_api_key"  # or GOOGLE_API_KEY
# export PROVIDER="gemini"                   # macOS/Linux
# export GEMINI_API_KEY="your_gemini_api_key"
```

5) Run the app:

```bash
python app.py
```

The app runs at `http://localhost:5000`.

## How It Works

- The homepage (`/`) shows a large textarea where you can share your thoughts.
- On submit, the text is sent to the LLM, which returns an empathetic response.
- If distress keywords (e.g., "suicide", "hopeless", "depressed") are detected, a helpline panel is displayed.

## Environment Variables

- `OPENAI_API_KEY`: Your API key to access the LLM.

## Notes on Safety

- MindCare is not a substitute for professional care.
- In emergencies or if you feel in danger, please contact local emergency services or crisis hotlines.

## Future Scope

- Add multilingual support and regional helpline detection
- Store conversation history (with user consent) for continuity
- Add grounding exercises and guided breathing modules
- Integrate with other model providers via an abstraction layer

## License

MIT License


