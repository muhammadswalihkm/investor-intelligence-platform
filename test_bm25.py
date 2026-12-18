from rank_bm25 import BM25Okapi

documents = [
    "Apple revenue increased",
    "Tesla revenue decreased",
    "Apple launched products"
]

tokenized_docs = [
    doc.lower().split() for doc in documents
]

bm25 = BM25Okapi(tokenized_docs)

query = "Apple revenue".lower().split()

scores = bm25.get_scores(query)

for doc, score in zip(documents, scores):
    print(doc, score)