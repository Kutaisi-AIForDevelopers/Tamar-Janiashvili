import math
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def get_embeddings(texts):
    # ამოცანა 1: იღებს ტექსტების სიას, აბრუნებს ვექტორების სიას
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=texts,
    )
    vectors = []
    for item in response.data:
        vectors.append(item.embedding)
    return vectors


def cosine_similarity(a, b):
    # ამოცანა 2: იღებს ორ ვექტორს, აბრუნებს მათ მსგავსებას
    dot = 0
    sum_a = 0
    sum_b = 0
    for x, y in zip(a, b):
        dot += x * y       # ნაბიჯი 1: გამრავლება და შეკრება
        sum_a += x ** 2
        sum_b += y ** 2

    length_a = math.sqrt(sum_a)  # ნაბიჯი 2: ვექტორების სიგრძე
    length_b = math.sqrt(sum_b)

    return dot / (length_a * length_b)  # ნაბიჯი 3: გაყოფა
