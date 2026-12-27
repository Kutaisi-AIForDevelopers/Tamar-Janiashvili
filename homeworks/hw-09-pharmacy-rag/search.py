# ძიება: ლექტორის search.py-ის პრინციპი (კვირა 9).
import math
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

# API key იკითხება ამავე საქაღალდის .env-დან (ნიმუში: .env.example)
load_dotenv(Path(__file__).parent / ".env")

client = OpenAI()


def get_embeddings(texts):
    response = client.embeddings.create(model="text-embedding-3-small", input=texts)
    return [item.embedding for item in response.data]


def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.hypot(*a) * math.hypot(*b))


def find_chunks(question, chunks, limit=3):
    # წესების ვექტორები მხოლოდ პირველ კითხვაზე ითვლება
    if "vector" not in chunks[0]:
        vectors = get_embeddings([chunk["text"] for chunk in chunks])
        for chunk, vector in zip(chunks, vectors):
            chunk["vector"] = vector

    question_vector = get_embeddings([question])[0]
    results = []
    for chunk in chunks:
        score = cosine_similarity(question_vector, chunk["vector"])
        results.append({"score": score, "source": chunk["source"], "text": chunk["text"]})
    results.sort(key=lambda item: item["score"], reverse=True)
    return results[:limit]
