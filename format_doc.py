from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import sys

def format_document(input_path, output_path):
    doc = Document(input_path)
    
    seen_text = set()
    paragraphs_to_remove = []
    
    toc_index = -1
    for i, p in enumerate(doc.paragraphs):
        if "Table of Contents" in p.text:
            toc_index = i
            break
            
    start_format_idx = toc_index if toc_index != -1 else 20
    
    for i, p in enumerate(doc.paragraphs):
        if i < start_format_idx:
            continue
            
        text = p.text.strip()
        if len(text) > 40:
            if text in seen_text:
                paragraphs_to_remove.append(p)
                continue
            else:
                seen_text.add(text)
        
        if not p.style.name.startswith('Heading'):
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(14)

    for p in paragraphs_to_remove:
        p_element = p._element
        p_element.getparent().remove(p_element)
        
    doc.save(output_path)
    print(f"Removed {len(paragraphs_to_remove)} duplicated paragraphs.")
    print(f"Saved formatted document to {output_path}")

if __name__ == '__main__':
    format_document('Pre-Master Project copy-1 final.docx', 'Pre-Master Project copy-1 final_Formatted.docx')
