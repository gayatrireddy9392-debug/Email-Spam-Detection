from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

model = pickle.load(open("models/model.pkl", "rb"))
vectorizer = pickle.load(open("models/vectorizer.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/predict", methods=["POST"])
def predict():
    message = request.form["message"]

    vector = vectorizer.transform([message])

    prediction = model.predict(vector)[0]

    if prediction == 1:
        result = "🚨 Spam Email"
    else:
        result = "✅ Not Spam"

    return render_template(
        "index.html",
        prediction=result,
        message=message
    )

if __name__ == "__main__":
    app.run(debug=True)