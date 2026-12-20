# 🎫 Support Ticket Classification System

A Python-based Support Ticket Classification System that analyzes customer issues, predicts their categories using Machine Learning, and assigns priority levels to help organize customer support requests.

## 📌 Project Overview

Customer support teams receive different types of queries every day. Manually identifying and organizing each issue can take time.

This project demonstrates how Python and Machine Learning can help classify customer support messages into categories such as Payment, Login, Delivery, Refund, and Application issues.

The project includes a Flask web application and command-line implementations.

## ✨ Features

- Classifies customer issues into predefined categories.
- Uses **CountVectorizer** for text feature extraction.
- Uses **Multinomial Naive Bayes** for machine-learning predictions.
- Displays a prediction confidence estimate.
- Assigns High, Medium, or Low priority.
- Provides a Flask-based web interface.
- Includes a command-line ticket management program.
- Displays ticket summaries and supports searching by customer name in the CLI program.

## 🧠 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Flask | Web application |
| Scikit-learn | Machine Learning |
| CountVectorizer | Text feature extraction |
| Multinomial Naive Bayes | Ticket classification |
| HTML | Web interface |

## 📂 Project Structure

```text
SUPPORT-TICKECT-CLASSIFICATION/
│
├── templates/
│   └── index.html
│
├── app.py
├── main.py
├── ml_model.py
├── interns screenshot.png
└── README.md
```

## 🏷️ Ticket Categories

The machine-learning implementation recognizes these categories:

- Payment Issue
- Login Issue
- Delivery Issue
- Refund Issue
- Application Issue
- General Issue

## ⚡ Priority Classification

| Priority | Categories |
|---|---|
| High | Payment, Refund |
| Medium | Login, Delivery |
| Low | Application, General |

## 🖥️ Application Screenshot

![Support Ticket Classification Application](interns%20screenshot.png)

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/keerthijulakanti06-lang/SUPPORT-TICKECT-CLASSIFICATION.git
```

### 2. Open the Project Folder

```bash
cd SUPPORT-TICKECT-CLASSIFICATION
```

### 3. Install Dependencies

```bash
pip install flask scikit-learn
```

### 4. Run the Flask Application

```bash
python app.py
```

### 5. Open in Your Browser

Visit:

```text
http://127.0.0.1:5000/
```

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Python programming.
- Basic Natural Language Processing concepts.
- Text feature extraction.
- Machine Learning model implementation.
- Flask web application development.
- Connecting a machine-learning model with a web interface.

## 🔮 Future Improvements

- Train the model with a larger and more diverse dataset.
- Improve classification accuracy through model evaluation.
- Add a database to store customer tickets.
- Introduce ticket status management.
- Build an admin dashboard for ticket monitoring.

## 👩‍💻 Author

**Julakanti Srisai Keerthana**

B.Tech – Computer Science and Engineering (AIML)

GitHub: [keerthijulakanti06-lang](https://github.com/keerthijulakanti06-lang)

---

⭐ If you find this project interesting, feel free to explore the repository!
