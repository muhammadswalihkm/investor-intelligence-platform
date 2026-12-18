import os
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import SearchIndex

load_dotenv()
from azure.search.documents.indexes.models import (
    SimpleField,
    SearchableField,
    SearchField,
    SearchFieldDataType,
    HnswAlgorithmConfiguration,
    VectorSearchProfile,
    VectorSearch
)

fields = [
    SimpleField(
        name="id",
        type=SearchFieldDataType.String,
        key=True
    ),
    SimpleField(
        name="company",
        type=SearchFieldDataType.String,
        filterable=True
    ),
    SimpleField(
        name="year",
        type=SearchFieldDataType.String,
        filterable=True
    ),
    SimpleField(
        name="source_file",
        type=SearchFieldDataType.String,
        filterable=True
    ),
    SearchableField(
        name="content",
        type=SearchFieldDataType.String
    ),
    SearchField(
    name="content_vector",
    type=SearchFieldDataType.Collection(
        SearchFieldDataType.Single
    ),
    searchable=True,
    vector_search_dimensions=1536,
    vector_search_profile_name="vector-profile"
)
]

vector_search = VectorSearch(
    algorithms=[
        HnswAlgorithmConfiguration(
            name="hnsw-config"
        )
    ],
    profiles=[
        VectorSearchProfile(
            name="vector-profile",
            algorithm_configuration_name="hnsw-config"
        )
    ]
)

client = SearchIndexClient(
    endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
    credential=AzureKeyCredential(
        os.getenv("AZURE_SEARCH_API_KEY")
    )
)

index = SearchIndex(
    name=os.getenv("AZURE_SEARCH_INDEX_NAME"),
    fields=fields,
    vector_search=vector_search
)

client.create_or_update_index(index)

print(f"Index '{index.name}' created successfully.")