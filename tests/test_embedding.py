
from app.embedding import generate_embeddings

# Sample document chunks
sample_chunks = [
    {
        "chunk_id": 1,
        "text": "AWS provides cloud computing services."
    },
    {
        "chunk_id": 2,
        "text": "Amazon S3 is an object storage service."
    },
    {
        "chunk_id": 3,
        "text": "Amazon EC2 provides virtual servers."
    }
]

# Generate embeddings
embeddings = generate_embeddings(sample_chunks)

print("\nEmbedding generation successful!")

print("Total chunks:", len(sample_chunks))
print("Embedding shape:", embeddings.shape)
print("First vector:", embeddings[0][:5])
