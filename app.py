
from flask import Flask, render_template, request
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

app = Flask(__name__)

# Training data
messages = [
    "my payment failed",
    "money deducted from account",
    "payment is not working",
    "I cannot login",
    "unable to access account",
    "login problem",
    "my delivery is late",
    "where is my order",
    "delivery not received",
    "I need a refund",
    "refund is pending",
    "return my money",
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

# Train the model
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)

model = MultinomialNB()
model.fit(X, categories)


@app.route("/", methods=["GET", "POST"])
def home():

    category = ""
    priority = ""
    confidence = ""

    if request.method == "POST":

        issue = request.form["issue"]

        new_data = vectorizer.transform([issue])

        prediction = model.predict(new_data)

        probabilities = model.predict_proba(new_data)

        category = prediction[0]
        confidence = round(max(probabilities[0]) * 100, 2)

        if category in ["Payment Issue", "Refund Issue"]:
            priority = "High"

        elif category in ["Login Issue", "Delivery Issue"]:
            priority = "Medium"

        else:
            priority = "Low"

    return render_template(
        "index.html",
        category=category,
        priority=priority,
        confidence=confidence
    )


if __name__ == "__main__":
    app.run(debug=True)
