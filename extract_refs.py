text = open('clean_docx.txt', encoding='utf-8').read()
ref_index = text.rfind('References')
if ref_index != -1:
    references_text = text[ref_index:ref_index+2000]
    with open('extracted_refs.txt', 'w', encoding='utf-8') as f:
        f.write(references_text)
