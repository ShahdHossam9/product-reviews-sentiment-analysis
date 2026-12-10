import re
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.text import WD_BREAK

def fix_document(file_path):
    doc = Document(file_path)
    
    seen_text = set()
    paragraphs_to_remove = []
    
    # Skip first page / TOC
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
        
        # Deduplication
        if len(text) > 40 and not text.lower().startswith('chapter'):
            if text in seen_text:
                paragraphs_to_remove.append(p)
                continue
            else:
                seen_text.add(text)
                
        # Format chapters
        if re.match(r'^Chapter\s+\d+', text, re.IGNORECASE):
            # Chapter title formatting
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(200)
            
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(24)
                run.bold = True
                
            # Add page break before
            p_before = p.insert_paragraph_before('')
            p_before.add_run().add_break(WD_BREAK.PAGE)
            
            # Add page break after
            p.add_run().add_break(WD_BREAK.PAGE)
            
        else:
            # General formatting for the rest of the text
            if not p.style.name.startswith('Heading'):
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(14)
                    
    for p in paragraphs_to_remove:
        p_element = p._element
        p_element.getparent().remove(p_element)
        
    doc.save(file_path)

if __name__ == '__main__':
    try:
        fix_document('Pre-Master Project copy-1 final.docx')
        print("Success")
    except Exception as e:
        import traceback
        traceback.print_exc()
