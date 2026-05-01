🤖 AI Chatbot (TF-IDF + Wikipedia Integration)

A simple AI chatbot built using Python and Tkinter that can answer basic questions using NLP techniques and fetch additional information from Wikipedia when needed.

🚀 Features

Interactive chatbot UI using Tkinter
🧠 NLP-based response system using TF-IDF Vectorizer
📊 Cosine similarity for matching user queries
🌐 Wikipedia integration for unknown questions
⚡ Real-time chat interface

 🧠 How It Works

1. Predefined questions and answers are stored
2. User input is compared using TF-IDF vectorization
3. Cosine similarity is used to find the closest matching question
4. If similarity score > threshold → predefined answer is returned
5. If not → Wikipedia summary is fetched dynamically

🛠️ Tech Stack

Python 🐍
Tkinter (GUI)
Scikit-learn
NLP (TF-IDF)
Wikipedia API

⚙️ Installation & Setup

1. Clone the repository

bash
git clone https://github.com/your-username/ai-chatbot.git
cd ai-chatbot

2. Install dependencies

bash
pip install scikit-learn wikipedia

3. Run the application

bash
python chatbot.py

📸 Features Preview

Chat window with dark theme
User input box
Real-time responses
Wikipedia-based answers for unknown queries


📌 Example

User: What is Python?
Bot: Python is a powerful programming language.

User: What is Artificial Intelligence?
Bot: (Fetches summary from Wikipedia)

💡 Future Improvements

 Add voice input/output 🎤
Improve NLP using deep learning
Add chatbot memory
Deploy as web app (Streamlit / Flask)

👨‍💻 Author

Tejas L
MCA Student | Data Science Enthusiast | DevOps Explorer

 ⭐ Show Support

If you like this project, give it a ⭐ on GitHub!
