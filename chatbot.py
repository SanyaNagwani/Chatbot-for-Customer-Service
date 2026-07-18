import random
import nltk

# Download once
nltk.download('punkt', quiet=True)

print("=" * 50)
print("CUSTOMER SERVICE CHATBOT")
print("=" * 50)
print("Type 'bye' to exit")
print()

responses = {
    "hello": [
        "Hello! How can I help you today?",
        "Hi! Welcome to our customer support."
    ],
    "price": [
        "Our product starts at ₹999.",
        "The current price of our basic plan is ₹999."
    ],
    "shipping": [
        "Shipping usually takes 3-5 business days.",
        "Orders are delivered within 3 to 5 working days."
    ],
    "refund": [
        "You can request a refund within 7 days of purchase.",
        "Our refund policy allows returns within 7 days."
    ],
    "contact": [
        "You can contact us at support@example.com",
        "Email us at support@example.com"
    ],
    "hours": [
        "Customer support is available from 9 AM to 6 PM.",
        "Our support team works Monday to Saturday, 9 AM - 6 PM."
    ]
}

def get_response(user_input):
    user_input = user_input.lower()

    if any(word in user_input for word in ["hello", "hi", "hey"]):
        return random.choice(responses["hello"])

    elif any(word in user_input for word in ["price", "cost", "rate"]):
        return random.choice(responses["price"])

    elif any(word in user_input for word in ["shipping", "delivery", "deliver"]):
        return random.choice(responses["shipping"])

    elif any(word in user_input for word in ["refund", "return", "money back"]):
        return random.choice(responses["refund"])

    elif any(word in user_input for word in ["contact", "email", "phone"]):
        return random.choice(responses["contact"])

    elif any(word in user_input for word in ["hours", "timing", "open"]):
        return random.choice(responses["hours"])

    else:
        return "Sorry, I don't understand your question. Please ask about price, shipping, refund, contact, or support hours."

while True:
    user = input("You: ")

    if user.lower() == "bye":
        print("Bot: Thank you for contacting us. Have a great day!")
        break

    print("Bot:", get_response(user))