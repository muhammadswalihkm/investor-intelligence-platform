documents = [
    "Apple revenue increased in 2024",
    "Tesla revenue decreased in 2024",
    "Apple introduced new products"
]

inverted_index = {}

for index, document in enumerate(documents):

    words = document.lower().split()

    for word in words:

        if word not in inverted_index:
            inverted_index[word] = set()

        inverted_index[word].add(index)

for word, ids in inverted_index.items():
    print(word, ids)


result = inverted_index["apple"] & inverted_index["revenue"]

for index in result:
    print(documents[index])
    