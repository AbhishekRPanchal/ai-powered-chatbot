from nltk.chat.util import Chat, reflections
from datetime import datetime

knowledge_base = {

    "parrot":
        "A parrot is a colorful intelligent bird known for mimicking human speech.",

    "python":
        "Python is a high-level programming language used for web development, AI, and data science.",

    "ai":
        "Artificial Intelligence is the simulation of human intelligence using machines.",

    "machine learning":
        "Machine learning is a branch of AI where systems learn from data."
}

pairs = [

    [
        r"(hi|hello|hey)",
        ["Hello! Welcome to AI Customer Support."]
    ],

    [
        r"(.*)your name ?",
        ["I am an AI-powered chatbot."]
    ],

    [
        r"(.*)help(.*)",
        ["Sure! Please explain your issue."]
    ],

    [
        r"(.*)refund(.*)",
        ["Refunds are processed within 5-7 business days."]
    ],

    [
        r"(.*)delivery(.*)",
        ["Delivery usually takes 3-5 business days."]
    ],

    [
        r"(.*)payment failed(.*)",
        ["Please retry using another payment method."]
    ],

    [
        r"(.*)time(.*)",
        [f"The current time is {datetime.now().strftime('%H:%M:%S')}"]
    ],

    [
        r"(bye|exit)",
        ["Goodbye! Have a nice day."]
    ]
]

chatbot = Chat(pairs, reflections)


def get_response(message):

    message = message.lower()

    for key in knowledge_base:

        if key in message:

            return knowledge_base[key]

    response = chatbot.respond(message)

    if response:

        return response

    return "Sorry, I didn't understand. Please rephrase."