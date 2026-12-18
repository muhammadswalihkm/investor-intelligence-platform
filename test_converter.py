from ingestion.pdf_to_markdown import PDFToMarkdownConverter

converter = PDFToMarkdownConverter()

result = converter.convert_pdf(
    pdf_path="data/raw/apple_2024.pdf",
    output_dir="data/markdown"
)

print(result)