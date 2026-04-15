import tkinter as tk
from tkinter import scrolledtext
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import wikipedia

# ------------------ KNOWLEDGE BASE ------------------
questions = [
    "hello", "hi", "hey",
    "how are you",
    "what is your name",
    "what can you do",
    "tell me about python",
    "what is eye project",
    "bye"
]

answers = [
    "Hey there! 👋",
    "Hello! 😊",
    "Hi! 😄",
    "I'm doing great! What about you?",
    "I am your smart AI chatbot 😎",
    "I can answer questions and help with projects!",
    "Python is a powerful programming language.",
    "Your eye project detects eyes and shows reports 👁️",
    "Goodbye! 👋"
]

vectorizer = TfidfVectorizer()

# ------------------ RESPONSE FUNCTION ------------------
def get_response(user_input):
    try:
        all_texts = questions + [user_input]
        vectors = vectorizer.fit_transform(all_texts)

        similarity = cosine_similarity(vectors[-1], vectors[:-1])
        index = similarity.argmax()
        score = similarity[0][index]

        if score > 0.4:
            return answers[index]

        return wikipedia.summary(user_input, sentences=2)

    except:
        return "😅 Sorry, I couldn't find a good answer."

# ------------------ GUI ------------------
window = tk.Tk()
window.title("AI Chatbot 🤖")
window.geometry("600x700")
window.configure(bg="#000000")  # black background

# Chat area
chat_area = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    font=("Arial", 12),
    bg="#000000",
    fg="white",
    insertbackground="white"
)
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Input box
user_input = tk.Entry(
    window,
    font=("Arial", 14),
    bg="#111111",
    fg="white",
    insertbackground="white"
)
user_input.pack(padx=10, pady=10, fill=tk.X)

def send_message(event=None):
    user_text = user_input.get().strip()
    if user_text == "":
        return

    chat_area.insert(tk.END, "You: " + user_text + "\n")
    response = get_response(user_text.lower())
    chat_area.insert(tk.END, "Bot: " + response + "\n\n")

    user_input.delete(0, tk.END)
    chat_area.yview(tk.END)

# Only Enter key (no button)
user_input.bind("<Return>", send_message)

window.mainloop()