
import sqlite3

# Connect to our existing FeedbackIQ database
connection = sqlite3.connect("feedbackiq.db")

# Create a cursor to execute SQL commands
cursor = connection.cursor()

# Get all customer reviews
cursor.execute("SELECT id, review FROM reviews")

# Read the results
reviews = cursor.fetchall()

# Close database connection
connection.close()

# Display customer reviews
print("Customer reviews from SQLite:")

for review in reviews:
    print("ID:", review[0])
    print("Review:", review[1])
    print("--------------------")
    from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Extract review text
documents = [review[1] for review in reviews]

# Convert reviews into embeddings
embeddings = model.encode(documents)

print("\nEmbedding process successful!")

print("Number of reviews:", len(documents))
print("Embedding dimensions:", embeddings.shape)

import chromadb

# Connect to ChromaDB
client = chromadb.PersistentClient(
    path="./feedbackiq_vectors"
)

# Create a collection for actual FeedbackIQ reviews
collection = client.get_or_create_collection(
    name="feedbackiq_live_reviews",
    metadata={"hnsw:space": "cosine"}
)

# Prepare unique IDs for SQLite reviews
ids = [f"sqlite_review_{review[0]}" for review in reviews]

# Store reviews and their embeddings
collection.upsert(
    ids=ids,
    documents=documents,
    embeddings=embeddings.tolist()
)

print("\nActual reviews stored in ChromaDB!")
print("Total stored reviews:", collection.count())

