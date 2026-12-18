import os
from dotenv import load_dotenv
from vectorstore.azure_ai_search import (
    AzureAISearchVectorStore,
    Retriever
)
from llm.azure_openai import get_openai_client

import json


load_dotenv()

vector_store = AzureAISearchVectorStore(
    endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
    api_key=os.getenv("AZURE_SEARCH_API_KEY"),
    index_name=os.getenv("AZURE_SEARCH_INDEX_NAME")
)

retriever = Retriever(vector_store.client)

documents = retriever.invoke(
    query="total net sales revenue",
    company="apple",
    year=2024,
    top_k=3
)

context = "\n\n".join(
    doc.page_content for doc in documents
)

question = "What was Apple's total revenue in 2024?"

# prompt = f"""
# Answer the question using only the provided context.
# If the information is unavailable, say so.

# Context:
# {context}

# Question:
# {question}
# """

prompt = f"""
Extract Apple's total revenue for 2024 using
only the provided context.

Return only a JSON object with these fields:
- company
- year
- revenue
- unit

Express revenue in USD millions.
If revenue is unavailable, return null for revenue.

Context:
{context}
"""

client = get_openai_client()

response = client.chat.completions.create(
    model=os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT"),
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

# print(response.choices[0].message.content)

response_text = response.choices[0].message.content

response_text = response_text.strip()

if response_text.startswith("```json"):
    response_text = response_text[7:]

if response_text.endswith("```"):
    response_text = response_text[:-3]

data = json.loads(response_text)

print(type(data))
print("Company:", data["company"])
print("Year:", data["year"])
print("Revenue:", data["revenue"])
print("Unit:", data["unit"])