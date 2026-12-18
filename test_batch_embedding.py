import os
from dotenv import load_dotenv
from langchain_openai import AzureOpenAIEmbeddings

load_dotenv(override=True)

embeddings = AzureOpenAIEmbeddings(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    openai_api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_deployment=os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT"),
    model=os.getenv("AZURE_OPENAI_EMBEDDING_MODEL")
)

sentences = [
    "Apple reported strong revenue growth.",
    "iPhone sales increased.",
    "Operating income also increased.",
    "Elephants are large mammals."
]

vectors = embeddings.embed_documents(sentences)

print("Number of embeddings:", len(vectors))
print("Dimensions:", len(vectors[0]))