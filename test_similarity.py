import math
from llm.azure_openai import get_embeddings


def cosine_similarity(a, b):

    dot_product = sum(x * y for x, y in zip(a, b))

    magnitude_a = math.sqrt(sum(x * x for x in a))
    magnitude_b = math.sqrt(sum(y * y for y in b))

    return dot_product / (magnitude_a * magnitude_b)


embeddings = get_embeddings()

sentences = [
    "Apple's revenue increased in 2024.",
    "Apple's sales grew during 2024.",
    "Elephants are the largest land animals."
]

vectors = embeddings.embed_documents(sentences)

print("Similar sentences:",
      cosine_similarity(vectors[0], vectors[1]))

print("Different sentences:",
      cosine_similarity(vectors[0], vectors[2]))