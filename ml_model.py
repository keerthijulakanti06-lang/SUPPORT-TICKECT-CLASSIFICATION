
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

messages = [
    "my payment failed",
    "money deducted from my account",
    "payment is not working",
    "I cannot login",
    "unable to access my account",
    "login problem",
    "my delivery is late",
    "where is my order",
    "delivery not received",
    "I need a refund",
    "refund is pending",
    "please return my money",
    "my app is not working",
    "application keeps crashing",
    "general information needed"
]

categories = [
    "Payment Issue", "Payment Issue", "Payment Issue",
    "Login Issue", "Login Issue", "Login Issue",
    "Delivery Issue", "Delivery Issue", "Delivery Issue",
    "Refund Issue", "Refund Issue", "Refund Issue",
    "Application Issue", "Application Issue",
    "General Issue"
]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)

model = MultinomialNB()
model.fit(X, categories)

print("================================")
print(" SUPPORT TICKET CLASSIFICATION")
print("================================")

while True:

    issue = input("\nEnter customer problem (or type exit): ")

    if issue.lower() == "exit":
        print("Thank you for using our system!")
        break

    new_data = vectorizer.transform([issue])

    prediction = model.predict(new_data)
    probabilities = model.predict_proba(new_data)

    confidence = max(probabilities[0]) * 100

    print("\nPredicted Category:", prediction[0])
    print("Prediction Confidence:", round(confidence, 2), "%")

    if prediction[0] in ["Payment Issue", "Refund Issue"]:
        priority = "High"

    elif prediction[0] in ["Login Issue", "Delivery Issue"]:
        priority = "Medium"

    else:
        priority = "Low"

    print("Priority:", priority)
    print("Status: Open")
