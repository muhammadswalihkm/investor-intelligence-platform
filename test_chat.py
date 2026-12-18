import os
from llm.azure_openai import get_openai_client

client = get_openai_client()

response = client.chat.completions.create(
    model=os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT"),
    messages=[
        {
            "role": "user",
            "content": "Explain RAG in one sentence."
        }
    ]
)

print(response.choices[0].message.content)