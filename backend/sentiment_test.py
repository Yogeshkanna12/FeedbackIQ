
from transformers import pipeline

# Load a pretrained sentiment analysis model
sentiment_analyzer = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment-latest"
)

# Test customer reviews
reviews = [
    "The service was excellent!",
    "The product quality was very poor.",
    "The delivery arrived yesterday."
]

# Analyse each review
for review in reviews:
    result = sentiment_analyzer(review)

    print("Review:", review)
    print("Sentiment:", result[0]["label"])
    print("Confidence:", result[0]["score"])
    print("-------------------------")
