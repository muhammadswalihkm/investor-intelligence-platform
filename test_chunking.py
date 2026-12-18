from llm.azure_openai import get_embeddings
from ingestion.semantic_chunker import chunk_markdown
from pathlib import Path
embeddings = get_embeddings()

chunks = chunk_markdown(
    markdown_file="data/markdown/apple_2024.md",
    embeddings=embeddings
)


output_dir = Path("data/chunks")
output_dir.mkdir(parents=True, exist_ok=True)

for index, chunk in enumerate(chunks):

    file_path = output_dir / f"chunk_{index + 1}.md"

    file_path.write_text(
        chunk.page_content,
        encoding="utf-8"
    )

    print(
        f"Chunk {index + 1}: "
        f"{len(chunk.page_content)} characters"
    )