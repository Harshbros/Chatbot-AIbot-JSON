from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

API_URL = "https://api-inference.huggingface.co/models/gpt2"  # replace with the HF model you want
API_KEY = os.getenv("HF_API_KEY")  # your Hugging Face read token

headers = {"Authorization": f"Bearer {API_KEY}"}

@app.route('/')
def home():
    return render_template('chat.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    if not user_message:
        return jsonify({"reply": "No message received."})

    payload = {"inputs": user_message}

    try:
        response = requests.post(API_URL, headers=headers, json=payload)
        response.raise_for_status()
        output = response.json()

        # Hugging Face text generation output varies by model
        # Usually it's [{"generated_text": "..." }]
        if isinstance(output, list) and "generated_text" in output[0]:
            reply = output[0]["generated_text"]
        else:
            reply = "🤖 Could not generate a proper response."
    except Exception as e:
        print(e)
        reply = "⚠️ Error contacting Hugging Face API."

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
