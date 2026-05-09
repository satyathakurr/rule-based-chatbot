import re

intents = {

    "greeting": [
        r"hi",
        r"hello",
        r"hey"
    ],

    "goodbye": [
        r"bye",
        r"goodbye",
        r"see you"
    ],

    "help": [
        r"help",
        r"support",
        r"assist"
    ],

    "smalltalk": [
        r"how are you",
        r"what's up"
    ],

    "thanks": [
        r"thanks",
        r"thank you"
    ],

    "creator": [
        r"who made you",
        r"who created you"
    ],

    "time": [
        r"time",
        r"current time"
    ]
}


responses = {

    "greeting": [
        "Hello! How can I help you?",
        "Hi there!",
        "Hey!"
    ],

    "goodbye": [
        "Goodbye!",
        "See you later!"
    ],

    "help": [
        "I can answer questions and chat with you."
    ],

    "smalltalk": [
        "I'm doing great!",
        "All systems running perfectly!"
    ],

    "thanks": [
        "You're welcome!",
        "Happy to help!"
    ],

    "creator": [
        "I was created by Satya using Python."
    ],

    "time": [
        "Checking current time..."
    ]
}