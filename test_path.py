from pathlib import Path

pdf_file = Path("data/raw/apple_2024.pdf")

print(pdf_file.name)
print(pdf_file.stem)
print(pdf_file.suffix)
print(pdf_file.parent)
print(pdf_file.exists())
print(pdf_file.resolve())

folder = Path("data")
file_path = folder / "raw" / "apple_2024.pdf"

print(file_path)