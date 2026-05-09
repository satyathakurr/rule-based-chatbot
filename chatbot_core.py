import random
import re
from datetime import datetime
from intents import intents, responses
from knowledge_base import knowledge_base


def detect_intent(user_input):
    user_input = user_input.lower()

    for intent, patterns in intents.items():
        for pattern in patterns:
            if re.search(rf"\b{pattern}\b", user_input):
                return intent
    return None


def search_knowledge_base(user_input):
    user_input = user_input.lower()

    for key, value in knowledge_base.items():
        if key in user_input:
            return value
    return None


def get_response(user_input):
    user_input = user_input.lower()

    if "time" in user_input:
        return f"Current time is {datetime.now().strftime('%H:%M:%S')}"

    kb = search_knowledge_base(user_input)
    if kb:
        return kb

    intent = detect_intent(user_input)
    if intent:
        return random.choice(responses[intent])

    return "Sorry, I don't understand that."