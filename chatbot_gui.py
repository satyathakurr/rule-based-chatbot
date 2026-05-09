import tkinter as tk
from tkinter import scrolledtext
import random
import re
from datetime import datetime

from intents import intents, responses
from knowledge_base import knowledge_base


# ---------------- LOGGING ----------------
def log_conversation(user, bot):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("chat_history.txt", "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}]\n")
        file.write(f"User: {user}\n")
        file.write(f"Bot: {bot}\n\n")


# ---------------- NLP LOGIC ----------------
def detect_intent(user_input):
    user_input = user_input.lower()

    for intent, patterns in intents.items():
        for pattern in patterns:
            if re.search(pattern, user_input):
                return intent
    return None


def search_knowledge_base(user_input):
    user_input = user_input.lower()

    for key in knowledge_base:
        if key in user_input:
            return knowledge_base[key]
    return None


def chatbot_response(user_input):
    user_input = user_input.lower()

    # time
    if "time" in user_input:
        return "Current time is " + datetime.now().strftime("%H:%M:%S")

    # knowledge base
    kb = search_knowledge_base(user_input)
    if kb:
        return kb

    # intent
    intent = detect_intent(user_input)
    if intent:
        return random.choice(responses[intent])

    return "Sorry, I don't understand that."


# ---------------- GUI ----------------
def send_message():
    user_text = entry.get()
    if not user_text.strip():
        return

    chat_window.insert(tk.END, "You: " + user_text + "\n")

    bot_reply = chatbot_response(user_text)

    chat_window.insert(tk.END, "Bot: " + bot_reply + "\n\n")

    log_conversation(user_text, bot_reply)

    entry.delete(0, tk.END)


def on_enter(event):
    send_message()


# Main Window
window = tk.Tk()
window.title("AI Chatbot")
window.geometry("500x600")


# Chat area
chat_window = scrolledtext.ScrolledText(window, wrap=tk.WORD)
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
chat_window.insert(tk.END, "AI Chatbot Started!\nType your message below...\n\n")


# Input box
entry = tk.Entry(window, font=("Arial", 14))
entry.pack(padx=10, pady=5, fill=tk.X)
entry.bind("<Return>", on_enter)


# Send button
send_button = tk.Button(window, text="Send", command=send_message)
send_button.pack(pady=5)


window.mainloop()