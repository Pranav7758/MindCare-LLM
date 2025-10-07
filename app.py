import os
import re
import requests
import json
from typing import Dict, Optional

from flask import Flask, render_template, request


app = Flask(__name__)


DISTRESS_KEYWORDS = [
    # This list is intentionally conservative; it is used as a signal to display helpline info
    "suicide", "suicidal", "kill myself", "self-harm", "self harm", "cutting",
    "hopeless", "worthless", "no way out", "can't go on", "end it",
    "depressed", "deeply depressed", "severely depressed", "overwhelmed",
]


def detect_distress_info(user_text: str) -> Optional[Dict[str, str]]:
    if not user_text:
        return None
    lowered = user_text.lower()
    for keyword in DISTRESS_KEYWORDS:
        if re.search(r"\b" + re.escape(keyword) + r"\b", lowered):
            # Minimal helpline set; encourage contacting local services immediately
            return {
                "title": "If you are in immediate danger, please seek help now.",
                "us": "United States: Call or text 988 (Suicide & Crisis Lifeline)",
                "in": "India: AASRA 24x7 Helpline: +91-9820466726",
                "intl": "International: Visit iasp.info/resources/Crisis_Centres/ for local helplines",
            }
    return None


def setup_gemini():
    """Set up and configure the Gemini API client."""
    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Missing GEMINI_API_KEY environment variable. Please set it before running."
        )
    genai.configure(api_key=api_key)
    return genai


def generate_empathetic_reply(user_text: str) -> str:
    """Query Gemini API for an empathetic, supportive response."""
    system_prompt = (
        "You are MindCare, a compassionate mental health support assistant. "
        "Respond with empathy, reflective listening, and gentle guidance. "
        "Offer practical, non-clinical coping strategies (grounding, breathing, journaling). "
        "Do NOT provide medical diagnosis. Encourage seeking professional help when appropriate. "
        "If the user appears in crisis, gently suggest contacting local emergency or crisis hotlines. "
        "Keep responses concise (4-8 sentences) and approachable."
    )

    try:
        # Get API key
        api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise RuntimeError("Missing Gemini API key")
            
        # Set up the API endpoint
        model_name = "gemini-pro"
        url = f"https://generativelanguage.googleapis.com/v1/models/{model_name}:generateContent?key={api_key}"
        
        # Prepare the request payload
        payload = {
            "contents": [
                {
                    "role": "user",
                    "parts": [
                        {"text": f"{system_prompt}\n\nUser message: {user_text}"}
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.7,
                "topK": 40,
                "topP": 0.95,
                "maxOutputTokens": 1024
            }
        }
        
        # Make the API request
        response = requests.post(
            url, 
            headers={"Content-Type": "application/json"},
            json=payload
        )
        
        # Check for errors
        if response.status_code >= 400:
            print(f"API Error: {response.status_code} - {response.text}")
            raise Exception(f"API Error: {response.status_code}")
            
        # Parse the response
        response_json = response.json()
        
        # Extract and return the generated text
        if "candidates" in response_json and len(response_json["candidates"]) > 0:
            if "content" in response_json["candidates"][0]:
                content = response_json["candidates"][0]["content"]
                if "parts" in content and len(content["parts"]) > 0:
                    return content["parts"][0]["text"]
        
        raise Exception("Unexpected response format")
        
    except Exception as e:
        print(f"Error generating response: {str(e)}")
        return (
            "I'm sorry, I couldn't generate a response right now. Please try again in a moment. "
            f"(Error: {str(e)})"
        )


@app.route("/", methods=["GET", "POST"])
def index():
    ai_response = None
    helpline_info = None
    user_text = None

    if request.method == "POST":
        user_text = (request.form.get("user_input") or "").strip()
        if user_text:
            ai_response = generate_empathetic_reply(user_text)
            helpline_info = detect_distress_info(user_text)

    return render_template(
        "index.html",
        ai_response=ai_response,
        helpline_info=helpline_info,
        user_text=user_text or "",
    )


if __name__ == "__main__":
    # On Windows, `debug=True` can hold onto ports on crash; keep simple
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=True)


