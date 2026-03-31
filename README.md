# 💳 Loan Default Prediction System

## 🚀 Overview

This project is an end-to-end Machine Learning system that predicts whether a customer is likely to default on a loan. It uses a real-world German credit dataset and provides real-time predictions through a deployed API and web interface.

---

## 🎯 Features

* 📊 Data preprocessing and feature engineering
* 🤖 Machine Learning model (Random Forest)
* ⚖️ Class imbalance handling
* 🎯 Threshold tuning to improve recall of defaulters
* 🌐 FastAPI backend for real-time predictions
* 💻 Interactive frontend (HTML + JavaScript)
* ☁️ Deployed on cloud using Render

---

## 📈 Model Performance

* Accuracy: ~73%
* Recall (Defaulters): ~72%
* Focused on minimizing missed defaulters (business-critical)

---

## 🧠 Tech Stack

* Python
* Pandas, NumPy, Scikit-learn
* FastAPI
* HTML, CSS, JavaScript
* Render (Deployment)

---

## 🌐 Live Demo

👉 https://loan-default-api-0cfy.onrender.com/docs

---

## 🖥️ How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/mokshitha-k24/loan-default-predictor.git
cd loan-default-predictor
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the API

```bash
python -m uvicorn app.main:app --reload
```

### 4. Open frontend

Open `index.html` in your browser.

---
## 📸 UI Preview

![App Screenshot](screenshot.png)

## 🔌 API Endpoint

### POST /predict

#### Sample Input:

```json
{
  "Age": 35,
  "Sex": "male",
  "Job": 2,
  "Housing": "own",
  "Saving accounts": "little",
  "Checking account": "moderate",
  "Credit amount": 5000,
  "Duration": 24,
  "Purpose": "car"
}
```

#### Sample Output:

```json
{
  "default_probability": 0.54,
  "prediction": 1,
  "risk_level": "HIGH"
}
```

---

## 💡 Key Insights

* Improving recall is more important than accuracy in credit risk
* Threshold tuning significantly improves detection of defaulters
* End-to-end deployment demonstrates real-world ML application

---

## 👩‍💻 Author

**Mokshitha Kodakandla**

---

## ⭐ Future Improvements

* Add SHAP-based explainability
* Improve UI/UX design
* Deploy frontend online
