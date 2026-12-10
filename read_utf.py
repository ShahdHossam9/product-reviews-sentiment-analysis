import re
with open('extracted_docx_text.txt', 'r', encoding='utf-16le') as f:
    text = f.read()

# basic clean up
text = re.sub('<[^>]+>', ' ', text)
lines = [l.strip() for l in text.split(' ') if l.strip()]
joined = ' '.join(lines)

with open('clean_docx.txt', 'w', encoding='utf-8') as out:
    out.write(joined)
