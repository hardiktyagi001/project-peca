from flask import Flask, render_template, request, jsonify
import requests
import os 
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_URL = "https://router.huggingface.co/hf-inference/models/deepset/roberta-base-squad2"
API_HEADERS = {
    "Authorization": f"Bearer {os.getenv('HF_API_TOKEN')}",
    "Content-Type": "application/json",
    "Cache-Control": "no-cache"
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_msg = request.json.get('message', '').strip()
    print("User message:", user_msg)

    payload = {
        "inputs": {
            "question": user_msg,
            "context": "I am chatbot created by Hardik. I can greet people, answer friendly questions, tell my creator's name, give advice, and have casual conversations. When someone says 'Hi' or 'Hello', I respond with a greeting like 'Hello! How are you doing?😊'. If the user responds positively, I continue the conversation naturally, e.g., 'Okay, sounds great! What can I help you with?'. I like to sound friendly, helpful, and polite."
        }
    }
    print("Payload:", payload)

    try:
        response = requests.post(API_URL, headers=API_HEADERS, json=payload)
        print("Status Code:", response.status_code)
        print("Response Headers:", response.headers)
        print("Response Content:", response.text)

        result = response.json()
        if isinstance(result, list) and len(result) > 0 and 'answer' in result[0]:
            bot_reply = result[0]['answer']
        elif isinstance(result, dict) and 'answer' in result:
            bot_reply = result['answer']
        else:
            bot_reply = "I,m not sure how to answer that."

    except Exception as e:
        print("Exception occured:", e)
        bot_reply = "Sorry, something went wrong."

    print("Bot reply:", bot_reply)
    return jsonify({'reply': bot_reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)  
