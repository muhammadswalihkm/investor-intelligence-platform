from pathlib import Path
import tiktoken

text = Path("data/markdown/apple_2024.md").read_text(
    encoding="utf-8"
)

encoding = tiktoken.encoding_for_model(
    "text-embedding-3-small"
)

tokens = encoding.encode(text)

print("Characters:", len(text))
print("Tokens:", len(tokens))