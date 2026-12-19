
import chromadb
from sentence_transformers import SentenceTransformer
import json
import urllib.request

# 1. Load the embedding model
print("Loading embedding model...")
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# 2. Connect to the existing ChromaDB database
client = chromadb.PersistentClient(path="./feedbackiq_vectors")

collection = client.get_collection(
    name="feedbackiq_live_reviews"
)

# 3. Ask a business question
question = "What do customers complain about regarding product quality?"

print("\nBusiness Question:", question)

# 4. Convert the question into an embedding
question_embedding = model.encode([question])

# 5. Retrieve the three most relevant reviews
# 5. Retrieve the three most relevant reviews
results = collection.query(
    query_embeddings=question_embedding.tolist(),
    n_results=3
)

# Set minimum similarity threshold
similarity_threshold = 0.35

# 6. Prepare relevant reviews with their source IDs
sources = []

for review_id, review, distance in zip(
    results["ids"][0],
    results["documents"][0],
    results["distances"][0]
):
    similarity = 1 - distance

    if similarity >= similarity_threshold:
        sqlite_id = review_id.replace("sqlite_review_", "")

        sources.append(
            f"Review #{sqlite_id}: {review}"
        )

        print(
            f"Review #{sqlite_id} | Similarity: {similarity:.3f}"
        )
    else:
        print(
            f"Review #{review_id} excluded | Similarity: {similarity:.3f}"
        )

if not sources:
    print("\nNo relevant reviews found.")
    raise SystemExit

context = "\n".join(sources)

print("\nRetrieved Reviews:")
print(context)

# 7. Prepare the prompt for Llama
prompt = f"""
You are a customer feedback intelligence assistant.

Answer the business question using ONLY the customer reviews below.

If the reviews do not contain enough information, clearly say so.
Do not invent customer opinions or facts.
Mention the review numbers that support your answer.

Customer Reviews:
{context}

Business Question:
{question}
"""

# 8. Send the question and retrieved reviews to Ollama
print("\nGenerating AI answer...")

payload = {
    "model": "llama3.2:1b",
    "messages": [
        {
            "role": "user",
            "content": prompt
        }
    ],
    "stream": False
}

request = urllib.request.Request(
    "http://localhost:11434/api/chat",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"}
)

with urllib.request.urlopen(request, timeout=180) as response:
    data = json.loads(response.read().decode("utf-8"))

# 9. Display the generated answer
print("\n===== FEEDBACKIQ AI ASSISTANT =====")
print(data["message"]["content"])

# 10. Display supporting sources
print("\n===== SUPPORTING SOURCES =====")

for source in sources:
    print(source)
