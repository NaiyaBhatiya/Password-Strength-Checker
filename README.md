# 🔐 Password Strength Checker (Python + Streamlit)

A simple **Password Strength Checker** built using **Python** that evaluates how strong a password is and provides suggestions to improve weak passwords.

This project includes:
- A **Command Line Interface (CLI)** version
- A **Web-based interface using Streamlit**

The same password-checking logic is reused in both versions.

---

## 🚀 Features

- Rates passwords as **Weak / Medium / Strong**
- Calculates a strength score based on:
  - Password length
  - Uppercase and lowercase letters
  - Numbers
  - Special characters
- Detects common and easily guessable passwords
- Provides clear suggestions to improve password strength
- CLI-based interactive tool
- Simple and clean **Streamlit GUI**
- Beginner-friendly and easy-to-understand code

---

## 🛠️ Technologies Used

- Python 3
- Regular Expressions (`re`)
- Streamlit

---

## 📂 Project Structure

```
password_checker/
├── password_checker.py   # CLI password checker
├── streamlit_app.py      # Streamlit web application
├── RUN_GUIDE.txt         # Step-by-step run instructions
├── README.md             # Project documentation
```

---

## ▶️ How to Run the Project

### 1️⃣ Activate Virtual Environment

```bash
cd C:\Users\Naiya\cyber-projects
.\venv\Scripts\Activate.ps1
```

---

### 2️⃣ Run CLI Version

```bash
cd password_checker
python password_checker.py
```

You can:
- Enter a password to check its strength
- Type `exit` to quit

---

### 3️⃣ Run Web Version (Streamlit)

```bash
streamlit run streamlit_app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

---

## 📊 Example Output

```
Rating: Medium
Score: 5
Suggestions:
- Use a mix of uppercase, lowercase, digits, and symbols
```

---

## 🎯 Learning Outcomes

- Understanding of **password security fundamentals**
- Hands-on experience with **Python scripting**
- Reuse of core logic across **CLI and Web applications**
- Basic knowledge of **Streamlit**
- Practical beginner-level **cybersecurity project**

---

## ⚠️ Note

This project is for **learning and demonstration purposes only**.  
Passwords are not stored, logged, or transmitted.

---

## 👤 Author

**Naiya Bhatiya**  
BCA Semester 6  
Cybersecurity Enthusiast
