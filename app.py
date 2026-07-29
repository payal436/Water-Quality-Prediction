from flask import Flask, render_template, request, redirect, session
import pickle
import numpy as np
import mysql.connector
app = Flask(__name__)
app.secret_key = "secret123"
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="payal",
    database="water_quality",
    ssl_disabled=True
)
cursor = db.cursor()

# Load model
model = pickle.load(open("model.pkl", "rb"))



# ---------------- LOGIN ----------------

@app.route('/')
def home():
    return redirect('/login')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        cursor.execute(
            "SELECT * FROM users WHERE username=%s AND password=%s",
            (username, password)
        )

        user = cursor.fetchone()

        if user:
            session['user'] = username
            return redirect('/dashboard')
        else:
            return "Invalid Credentials"

    return render_template("login.html")


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        try:
            cursor.execute(
                "INSERT INTO users (username, password) VALUES (%s, %s)",
                (username, password)
            )
            db.commit()
            return redirect('/login')

        except mysql.connector.Error:
            return "Username already exists!"

    return render_template("register.html")

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')


# ---------------- DASHBOARD ----------------

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/login')

    return render_template("dashboard.html")


@app.route('/predict', methods=['POST'])
def predict():

    if 'user' not in session:
        return redirect('/login')

    data = []

    for x in request.form.values():
        if x.strip() == "":
            return "Please fill all water quality parameters"

        data.append(float(x))

    prediction = model.predict([data])[0]
    prob = model.predict_proba([data])[0]

    confidence = round(max(prob) * 100, 2)
    remaining = round(100 - confidence, 2)

    result = "Safe" if prediction == 1 else "Not Safe"

    cursor.execute(
    "INSERT INTO predictions(user_id, prediction, confidence) VALUES(%s,%s,%s)",
    (1, result, confidence)
)

    db.commit()

    return render_template(
        "dashboard.html",
        prediction=result,
        confidence=confidence,
        remaining=remaining
    )

# ---------------- REVIEWS ----------------

@app.route('/reviews', methods=['GET', 'POST'])
def reviews():

    if 'user' not in session:
        return redirect('/login')

    if request.method == 'POST':

        review = request.form['text']
        rating = request.form['rating']

        cursor.execute(
            "INSERT INTO reviews(username, review, rating) VALUES(%s,%s,%s)",
            (session['user'], review, rating)
        )

        db.commit()

    cursor.execute("SELECT username, review, rating FROM reviews")
    reviews = cursor.fetchall()

    return render_template("reviews.html", reviews=reviews)

# ---------------- ABOUT ----------------

@app.route('/about')
def about():
    if 'user' not in session:
        return redirect('/login')

    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)