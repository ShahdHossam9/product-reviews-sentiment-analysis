import re
text = open('clean_docx.txt', encoding='utf-8').read()

with open('extracted_segments.txt', 'w', encoding='utf-8') as f:
    # Just grab chunks of text
    chunks = text.split('.')
    for i, chunk in enumerate(chunks):
        if 'reference' in chunk.lower() or 'related' in chunk.lower() or 'study' in chunk.lower() or 'literature' in chunk.lower() or 'دراسات' in chunk.lower() or 'مراجع' in chunk.lower():
            f.write(f"Match {i}: {chunk}\n")
