import random
import re
from datetime import datetime
from colorama import Fore, init

from intents import intents, responses
from knowledge_base import knowledge_base

init(autoreset=True)


# ---------------- LOGGING ----------------
def log_conversation(user, bot):
    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("chat_history.txt", "a", encoding="utf-8") as file:
            file.write(f"[{timestamp}]\n")
            file.write(f"User: {user}\n")
            file.write(f"Bot: {bot}\n\n")

    except Exception as e:
        print(Fore.RED + f"[Logging Error] {e}")


# ---------------- INTENT DETECTION ----------------
def detect_intent(user_input):
    user_input = user_input.lower()

    for intent, patterns in intents.items():
        for pattern in patterns:

            # improved matching (word boundary)
            if re.search(rf"\b{pattern}\b", user_input):
                return intent

    return None


# ---------------- KNOWLEDGE BASE ----------------
def search_knowledge_base(user_input):
    user_input = user_input.lower()

    for key, value in knowledge_base.items():
        if key in user_input:
            return value

    return None


# ---------------- RESPONSE ENGINE ----------------
def chatbot_response(user_input):
    user_input = user_input.lower()

    # time feature
    if "time" in user_input:
        return f"Current time is {datetime.now().strftime('%H:%M:%S')}"

    # knowledge base
    kb_answer = search_knowledge_base(user_input)
    if kb_answer:
        return kb_answer

    # intent matching
    intent = detect_intent(user_input)
    if intent:
        return random.choice(responses[intent])

    return "Sorry, I don't understand that."


# ---------------- CHAT START ----------------
def start_chatbot():
    print(Fore.GREEN + "===================================")
    print(Fore.GREEN + "      AI CHATBOT STARTED")
    print(Fore.GREEN + "===================================")
    print(Fore.YELLOW + "Type 'exit' to quit.\n")

    while True:
        try:
            user_input = input(Fore.CYAN + "You: ").strip()

            if not user_input:
                continue

            if user_input.lower() == "exit":
                print(Fore.RED + "Bot: Goodbye!")
                break

            response = chatbot_response(user_input)

            print(Fore.MAGENTA + "Bot:", response)

            log_conversation(user_input, response)

        except KeyboardInterrupt:
            print(Fore.RED + "\nBot: Interrupted. Goodbye!")
            break

        except Exception as e:
            print(Fore.RED + f"Error: {e}")


# Run chatbot
if __name__ == "__main__":
    start_chatbot()