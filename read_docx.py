import sys
from docx import Document

try:
    doc = Document(r"c:\Users\SHAHD\OneDrive\master_project\Shahd Pre-Master Project copy-1 final_.docx")
    with open("docx_content.txt", "w", encoding="utf-8") as f:
        for p in doc.paragraphs:
            if p.text.strip():
                f.write(p.text + "\n")
    print("Success")
except Exception as e:
    print(f"Error: {e}")
