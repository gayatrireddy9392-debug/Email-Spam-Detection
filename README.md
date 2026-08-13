# 🛡️ AI-Based Email Spam Detection

An AI-powered web application that detects whether an email is **Spam** or **Not Spam (Ham)** using Machine Learning. The application supports both **direct email text input** and **email screenshot analysis using OCR**.

---

## 📌 Project Overview

Email spam and phishing messages are common cybersecurity threats. This project provides a simple and user-friendly web application that automatically analyzes email content and determines whether the message is likely to be spam.

The system uses **Natural Language Processing (NLP)** to convert email text into numerical features using **TF-IDF Vectorization**, followed by a **Machine Learning classification model** to identify spam messages.

The application also supports **email screenshots**. When a user uploads a screenshot, Optical Character Recognition (OCR) extracts the text from the image before sending it to the spam detection model.

---


## 🧠 How the System Works

### Method 1 — Text-Based Detection

```text
User enters email text
        ↓
Text preprocessing
        ↓
TF-IDF Vectorization
        ↓
Machine Learning Model
        ↓
Spam / Not Spam
```

## 🤖 Machine Learning Model

The project uses a text classification pipeline based on:

### TF-IDF Vectorization

TF-IDF (Term Frequency–Inverse Document Frequency) converts email text into numerical features that can be processed by the Machine Learning model.

### Naive Bayes Classification

A Naive Bayes classifier is used to classify the processed email into two categories:

* 🚨 **Spam**
* ✅ **Not Spam / Ham**

The model is trained using a labeled spam/ham dataset.

---

## 📊 Model Performance

The current trained model achieved an accuracy of approximately:

**96.59%**

> Accuracy may vary depending on dataset preprocessing, train/test split, and model configuration.

---

## 🚀 Future Enhancements

The project can be further improved by adding:

* 📊 Spam probability/confidence score
* 🔗 URL and phishing-link detection
* 📎 Attachment analysis
* 🧠 Advanced NLP models
* 🔐 Phishing email detection
* 📧 Real-time email integration
* 👤 User authentication
* 📈 Prediction history
* 📊 Admin dashboard
* 🌐 Cloud deployment
* 🗣️ Support for multiple languages

---

## 🎯 Project Objectives

The main objectives of this project are:

1. To develop an automated email spam detection system.
2. To apply Machine Learning techniques to email classification.
3. To use TF-IDF for extracting meaningful features from email text.
4. To provide a simple web interface for users.
5. To support spam detection from email screenshots using OCR.
6. To demonstrate the practical application of Machine Learning and NLP in cybersecurity.

---

## 📄 License

This project is developed for educational purposes.

You may modify and improve the project according to your requirements.
