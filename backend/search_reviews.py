
import chromadb
from sentence_transformers import SentenceTransformer

# 1. Load the embedding model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# 2. Connect to ChromaDB
client = chromadb.PersistentClient(
    path="./feedbackiq_vectors"
)

# 3. Access actual FeedbackIQ reviews
collection = client.get_collection(
    name="feedbackiq_live_reviews"
)

# 4. Business owner's question
question = "What problems are customers facing with product quality?"

# 5. Convert question into embedding
question_embedding = model.encode([question])

# 6. Search for relevant customer reviews
results = collection.query(
    query_embeddings=question_embedding.tolist(),
    n_results=3
)

# 7. Display search results
print("\nBusiness Question:", question)
print("\nRelevant Customer Reviews:\n")

for i, review in enumerate(results["documents"][0]):
    distance = results["distances"][0][i]

    print("Review:", review)
    print("Similarity:", round(1 - distance, 3))
    print("-" * 50)
