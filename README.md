# 💧 Water Quality Prediction System

A Machine Learning-based web application that predicts whether water is **Safe** or **Not Safe** for drinking using water quality parameters. The application is built using **Flask**, **Python**, **Scikit-Learn**, **MySQL**, and **HTML/CSS**.

---

## 📌 Features

- 🔐 User Registration & Login
- 💧 Water Quality Prediction using Machine Learning
- 📊 Prediction Confidence Score
- 📜 Prediction History (Stored in MySQL)
- ⭐ User Reviews & Ratings
- 👤 Session Management
- 📖 About Project Page
- 🎨 Responsive and User-Friendly Interface

---

## 🛠️ Technologies Used

### Frontend
- HTML5
- CSS3
- Bootstrap

### Backend
- Python
- Flask

### Machine Learning
- Scikit-Learn
- Random Forest Classifier
- NumPy
- Pandas

### Database
- MySQL

---

## 📂 Project Structure

```
Water-Quality-Prediction/
│
├── static/
│   ├── css/
│   ├── images/
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── reviews.html
│   ├── about.html
│
├── model.pkl
├── app.py
├── train_model.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/water-quality-prediction.git
```

### Go to Project Folder

```bash
cd water-quality-prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure MySQL

Create a database named:

```sql
CREATE DATABASE water_quality;
```

Import/Create required tables:

- users
- predictions
- reviews

Update database credentials inside `app.py`.

```python
host="localhost"
user="root"
password="YOUR_PASSWORD"
database="water_quality"
```

---

## ▶️ Run the Application

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

## 🤖 Machine Learning Model

Algorithm Used:

- Random Forest Classifier

The model predicts whether water is:

- ✅ Safe
- ❌ Not Safe

based on multiple water quality parameters.

---

## 📊 Input Parameters

The prediction is based on water quality attributes such as:

- Aluminium
- Ammonia
- Arsenic
- Barium
- Cadmium
- Chloramine
- Chromium
- Copper
- Fluoride
- Bacteria
- Viruses
- Lead
- Nitrates
- Nitrites
- Mercury
- Perchlorate
- Radium
- Selenium
- Silver
- Uranium

---

## 📸 Screenshots

- Login Page
- Register Page
- Dashboard
- Water Prediction
- Reviews
- About Page

(Add screenshots here)

---

## 🚀 Future Enhancements

- Password Encryption
- Email Verification
- Admin Dashboard
- Data Visualization Dashboard
- PDF Report Generation
- Cloud Deployment
- Real-time Water Monitoring Integration

---

## 👩‍💻 Author

**Payal Zope**

Final Year Engineering Student

---

## 📄 License

This project is developed for educational and academic purposes.
