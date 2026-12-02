# 💌 Is This Email a Scam or a Love Letter?

## SMS Spam Detection System

An interactive machine learning application that classifies SMS messages as **SPAM** or **HAM (Legitimate)** using Natural Language Processing (NLP) and Linear Support Vector Classification (LinearSVC).

## Features

- SMS message classification.
- TF-IDF text vectorization.
- LinearSVC machine learning model.
- Interactive Streamlit web interface.
- Input validation for empty messages.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## Machine Learning Models

Three models were trained and evaluated:

1. Multinomial Naive Bayes
2. Logistic Regression
3. LinearSVC

LinearSVC was selected as the final model.

**Test performance:**
- Accuracy: 98.07%
- Spam Precision: 96.64%
- Spam Recall: 87.79%
- Spam F1-Score: 92.00%

## Project Structure

```text
Spam_Love_Letter_Classifier/
├── dataset/
├── models/
│   ├── linear_svc_spam_classifier.pkl
│   └── tfidf_vectorizer.pkl
├── notebooks/
│   └── spam_classification.ipynb
├── src/
├── app.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository and navigate into the project directory.

Create and activate a virtual environment, then install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Dataset

Kaggle SMS Spam Collection Dataset.

## Disclaimer

This project is an educational machine learning demonstration. Predictions are not guaranteed to be correct for every real-world SMS message.


## 🚀 Live Demo

Try the deployed SMS Spam Detection application:

**[Launch Spam or Love Letter Detector](https://spam-love-letter-detector.streamlit.app/)**

Test the application by entering an SMS message to determine whether it is SPAM or HAM.

### 📊 Model Performance

- **Selected Model:** LinearSVC
- **Test Accuracy:** 98.07%
- **Spam Precision:** 96.64%
- **Spam Recall:** 87.79%
- **Spam F1-Score:** 92.00%