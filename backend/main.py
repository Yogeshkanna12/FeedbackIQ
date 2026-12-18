


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from transformers import pipeline
import sqlite3
import json

app = FastAPI()


# 1. Create SQLite database and timestamp column
def create_database():
    connection = sqlite3.connect("feedbackiq.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            review TEXT NOT NULL,
            sentiment TEXT NOT NULL,
            confidence REAL NOT NULL,
            complaints TEXT,
            recommendations TEXT
        )
    """)

    cursor.execute("PRAGMA table_info(reviews)")
    columns = [column[1] for column in cursor.fetchall()]

    if "created_at" not in columns:
        cursor.execute("""
            ALTER TABLE reviews
            ADD COLUMN created_at TEXT
        """)

    cursor.execute("""
        UPDATE reviews
        SET created_at = CURRENT_TIMESTAMP
        WHERE created_at IS NULL
    """)

    connection.commit()
    connection.close()


create_database()


# 2. Save analysed reviews
def save_review(review, sentiment, confidence, complaints, recommendations):
    connection = sqlite3.connect("feedbackiq.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO reviews (
            review,
            sentiment,
            confidence,
            complaints,
            recommendations,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
    """, (
        review,
        sentiment,
        confidence,
        json.dumps(complaints),
        json.dumps(recommendations)
    ))

    connection.commit()
    connection.close()


# 3. Detect customer complaints
def detect_complaints(review):
    complaint_categories = {
        "Delivery": ["late", "delay", "delayed", "damaged"],
        "Product Quality": ["poor", "broken", "defective", "bad quality"],
        "Customer Support": ["support", "response", "rude", "unhelpful"],
        "Pricing": ["expensive", "costly", "overpriced"]
    }

    detected_complaints = []
    review = review.lower()

    for category, keywords in complaint_categories.items():
        for keyword in keywords:
            if keyword in review:
                detected_complaints.append(category)
                break

    return detected_complaints


# 4. Generate business recommendations
def generate_recommendations(complaints):
    recommendation_guide = {
        "Delivery": "Improve delivery scheduling and monitor delivery delays.",
        "Product Quality": "Strengthen product quality inspections before dispatch.",
        "Customer Support": "Train support staff and improve response time.",
        "Pricing": "Review pricing strategy and consider customer affordability."
    }

    recommendations = []

    for complaint in complaints:
        if complaint in recommendation_guide:
            recommendations.append(
                recommendation_guide[complaint]
            )

    return recommendations


# 5. Load sentiment analysis model
sentiment_analyzer = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment-latest"
)


# 6. Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 7. Define review request format
class ReviewRequest(BaseModel):
    review: str


# 8. Welcome endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to FeedbackIQ API!"
    }


# 9. Submit and analyse customer review
@app.post("/reviews")
def receive_review(data: ReviewRequest):

    result = sentiment_analyzer(data.review)

    sentiment = result[0]["label"]
    confidence = result[0]["score"]

    complaints = detect_complaints(data.review)
    recommendations = generate_recommendations(complaints)

    save_review(
        data.review,
        sentiment,
        confidence,
        complaints,
        recommendations
    )

    return {
        "message": "Review analysed successfully!",
        "review": data.review,
        "sentiment": sentiment,
        "confidence": confidence,
        "complaints": complaints,
        "recommendations": recommendations
    }


# 10. Retrieve all saved reviews
@app.get("/reviews")
def get_reviews():

    connection = sqlite3.connect("feedbackiq.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, review, sentiment, confidence,
               complaints, recommendations, created_at
        FROM reviews
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    connection.close()

    saved_reviews = []

    for row in rows:
        saved_reviews.append({
            "id": row[0],
            "review": row[1],
            "sentiment": row[2],
            "confidence": row[3],
            "complaints": json.loads(row[4]) if row[4] else [],
            "recommendations": json.loads(row[5]) if row[5] else [],
            "created_at": row[6]
        })

    return saved_reviews
