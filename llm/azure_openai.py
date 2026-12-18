import os
from dotenv import load_dotenv
from langchain_openai import AzureOpenAIEmbeddings

from openai import AzureOpenAI

from pydantic import BaseModel

load_dotenv()


def get_embeddings() -> AzureOpenAIEmbeddings:

    return AzureOpenAIEmbeddings(
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        openai_api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
        azure_deployment=os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT"),
        model=os.getenv("AZURE_OPENAI_EMBEDDING_MODEL")
    )

def get_openai_client() -> AzureOpenAI:
    return AzureOpenAI(
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
    )

def get_structured_completion(
    prompt: str,
    response_model: type[BaseModel],
    model: str | None = None
) -> BaseModel:

    client = get_openai_client()

    model = model or os.getenv(
        "AZURE_OPENAI_CHAT_DEPLOYMENT"
    )

    response = client.beta.chat.completions.parse(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are an expert financial analyst."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        response_format=response_model
    )

    parsed = response.choices[0].message.parsed

    if parsed is None:
        raise ValueError("No structured response received")

    return parsed