# FeedbackIQ – Customer Feedback Intelligence

An AI-powered customer feedback analysis application that helps businesses understand customer opinions, identify common complaints, and discover opportunities for improvement.

## Overview

FeedbackIQ analyses customer reviews using sentiment analysis and rule-based complaint detection. It classifies feedback into Positive, Negative, and Neutral categories and provides actionable business improvement recommendations.

## Features

- **Sentiment Analysis:** Classifies customer reviews as Positive, Negative, or Neutral.
- **Confidence Score:** Displays the model's confidence score for each prediction.
- **Complaint Detection:** Identifies common issues such as delivery delays, product quality, customer support, and pricing.
- **Business Recommendations:** Suggests improvements based on detected complaints.
- **Analytics Dashboard:** Displays total reviews and sentiment distribution.
- **Visualisation:** Uses a pie chart to represent sentiment distribution.
- **Review History:** Stores and retrieves customer reviews with timestamps.

## Technology Stack

| Technology | Purpose |
|---|---|
| React.js | Frontend development |
| Vite | Frontend development server |
| Recharts | Data visualisation |
| Python | Backend programming |
| FastAPI | REST API development |
| Hugging Face Transformers | Sentiment analysis |
| CardiffNLP RoBERTa | Sentiment classification model |
| SQLite | Database storage |
| Git & GitHub | Version control |

## System Architecture

```text
Customer
   |
   v
React Frontend
   |
   v
FastAPI Backend
   |
   v
Sentiment Analysis Model
   |
   v
Complaint Detection
   |
   v
Recommendation Generation
   |
   v
SQLite Database
   |
   v
Dashboard Results
```

## How It Works

1. The user submits a customer review through the React interface.
2. The frontend sends the review to the FastAPI backend.
3. The Hugging Face sentiment model predicts the review's sentiment.
4. A keyword-based system detects common complaints.
5. A rule-based recommendation system suggests business improvements.
6. The review and analysis results are stored in SQLite.
7. The frontend displays the results and dashboard analytics.

## Installation and Setup

### Prerequisites

- Node.js and npm
- Python 3.12
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Yogeshkanna12/FeedbackIQ.git
cd FeedbackIQ
```

### 2. Set Up the Backend

```bash
cd backend
python -m venv venv
```

Activate the virtual environment:

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

Install the backend dependencies:

```bash
pip install fastapi uvicorn transformers torch
```

Start the backend:

```bash
uvicorn main:app --reload
```

Backend API: http://127.0.0.1:8000

API documentation: http://127.0.0.1:8000/docs

### 3. Set Up the Frontend

Open another terminal:

```bash
cd FeedbackIQ/frontend
npm install
npm install recharts
npm run dev
```

Frontend application: http://localhost:5173

## Current Limitations

- Sentiment predictions may not always be accurate.
- The sentiment model may not fully understand complex or mixed opinions.
- Complaint detection relies on predefined keywords.
- Business recommendations are generated using predefined rules rather than an LLM.
- The current system primarily supports English-language reviews.

## Future Enhancements

- Improve complaint detection using machine learning.
- Support multiple languages.
- Introduce LLM-powered business recommendations.
- Add advanced customer feedback analytics.
- Improve sentiment classification accuracy.

## Project Status

Core application implemented and tested with positive, negative, and neutral customer reviews.

---

**Developed as an AI and Web Development Internship Project.**