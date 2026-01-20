def reactive_agent(user_query):
    faq = {
        "refund policy": "You can request a refund within 7 days.",
        "support hours": "Our support hours are 9 AM – 6 PM IST."
    }

    for key in faq:
        if key in user_query.lower():
            return faq[key]

    return "Sorry, I don't have an answer for that."

print(reactive_agent("What is your refund policy?"))
