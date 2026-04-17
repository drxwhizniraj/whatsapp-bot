from flask import Flask, request
import requests
import os

app = Flask(__name__)

# Environment Variables (Render me set karna hai)
TWILIO_ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")
GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY")

@app.route("/webhook", methods=["POST"])
def whatsapp_reply():
    incoming_msg = request.form.get('Body')

    # Google AI API call
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GOOGLE_API_KEY}"
    
    data = {
        "contents": [{"parts":[{"text": incoming_msg}]}]
    }

    response = requests.post(url, json=data)
    result = response.json()

    try:
        reply = result['candidates'][0]['content']['parts'][0]['text']
    except:
        reply = "Sorry, kuch error aa gaya 😅"

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
<Message>{reply}</Message>
</Response>"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)