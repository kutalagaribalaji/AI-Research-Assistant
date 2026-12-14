
from app.chunker import split_text

sample_text = """
Amazon Web Services provides cloud computing services.
AWS has multiple regions and availability zones.
S3 is an object storage service.
EC2 provides virtual servers.
"""

chunks = split_text(
    sample_text,
    chunk_size=50,
    overlap=10
)

for chunk in chunks:
    print("\nChunk ID:", chunk["chunk_id"])
    print("Text:", chunk["text"])
    print("Start:", chunk["start_index"])
    print("End:", chunk["end_index"])

print("\nTotal chunks:", len(chunks))
