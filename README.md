# projectPeca

[11:18 am, 12/11/2025] Hardik 💛: 

🧠 PECA AI Chatbot using Flask & Hugging Face

Overview

This is an intelligent, conversational AI Chatbot built using Flask (Python) and Hugging Face Transformers API.
It can greet users, answer friendly questions, provide helpful responses, and hold natural conversations.
The chatbot was developed as part of a full-stack learning journey by Hardik.

⸻

🚀 Features
	•	🤖 Natural conversational replies using Hugging Face model (deepset/roberta-base-squad2)
	•	💬 Smart context-aware answers
	•	🎙️ Voice input option with mic button
	•	🌐 Frontend built with HTML, CSS, and JavaScript
	•	⚙️ Backend powered by Flask and REST API
	•	🔐 Secure API key management with .env file
	•	🪶 Lightweight and easy to run locally

⸻

🧩 Tech Stack

Frontend: HTML, CSS, JavaScript
Backend: Flask (Python)
AI Model: Hugging Face (Roberta-Base-Squad2)
API Integration: Requests Library
Environment Management: python-dotenv

Project Structure:

chatbot/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   └── index.html
│
├── app.py
├── .env
├── .gitignore
└── README.md

**Installation & Setup**

1. Clone the Repository

git clone https://github.com/<hardiktyagi001>/project-Peca.git
cd project-peca

2. Create and Activate Virtual Environment

python -m venv venv
venv\Scripts\activate        # For Windows
# or
source venv/bin/activate     # For Mac/Linux

3. Install Dependencies

pip install -r requirements.txt
(You can generate this file by running pip freeze > requirements.txt before upload.)

4. Create .env File

In your project root directory, create a file named .env and add:

 HF_API_TOKEN=your_huggingface_api_token_here

5. Run The Application

python app.py

Then Open your browser and visit:
http://127.0.0.1:5000/


🧠 Example Interaction

User: Hi
Chatbot: Hello! How are you doing? 😊
User: Great!
Chatbot: Okay, sounds great! What can I help you with?
User: Who created you?
Chatbot: I was created by Hardik Tyagi in September 2025.

⸻

🛡️ Security Note

Your Hugging Face API key is stored securely in the .env file and should never be uploaded to GitHub.
Add .env to your .gitignore file to keep it private.

⸻

📜 License

This project is open-source and available under the MIT License.

⸻

## 👨‍💻 Author

*Hardik Tyagi*

- 🌐 [LinkedIn](https://www.linkedin.com/in/hardik-tyagi-4347932ba)
- 💬 Feel free to reach out for collaborations or suggestions!