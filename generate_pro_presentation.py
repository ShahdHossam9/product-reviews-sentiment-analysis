from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

prs = Presentation()

# Professional colors
DARK_BLUE = RGBColor(0x00, 0x20, 0x60)
LIGHT_BLUE = RGBColor(0x33, 0x66, 0x99)
BLACK = RGBColor(0x00, 0x00, 0x00)

def format_title(title_shape, text, font_size=40):
    title_shape.text = text
    for paragraph in title_shape.text_frame.paragraphs:
        paragraph.alignment = PP_ALIGN.CENTER
        for run in paragraph.runs:
            run.font.bold = True
            run.font.name = 'Arial'
            run.font.size = Pt(font_size)
            run.font.color.rgb = DARK_BLUE

def format_content(text_frame, items):
    text_frame.clear()
    for item in items:
        p = text_frame.add_paragraph()
        p.text = item
        p.font.name = 'Arial'
        p.font.size = Pt(22)
        p.font.color.rgb = BLACK
        p.space_after = Pt(14)
        p.level = 0

# Slide 1: Title Slide
slide = prs.slides.add_slide(prs.slide_layouts[0])
title = slide.shapes.title
subtitle = slide.placeholders[1]
format_title(title, "Sentiment Analysis of Product Reviews\nMachine Learning Approach")
subtitle.text = "Pre-Master Project Presentation"
for p in subtitle.text_frame.paragraphs:
    for run in p.runs:
        run.font.size = Pt(24)
        run.font.color.rgb = LIGHT_BLUE
        run.font.name = 'Arial'

# Slide 2: Introduction
slide = prs.slides.add_slide(prs.slide_layouts[1])
format_title(slide.shapes.title, "1. Introduction", 36)
format_content(slide.placeholders[1].text_frame, [
    "• The exponential growth of e-commerce has generated massive customer reviews.",
    "• These reviews are a goldmine of insights into customer satisfaction.",
    "• Manual analysis is impossible at this scale.",
    "• Automated Sentiment Analysis helps businesses understand opinions quickly and make data-driven decisions."
])

# Slide 3: Problem Statement
slide = prs.slides.add_slide(prs.slide_layouts[1])
format_title(slide.shapes.title, "2. Problem Statement", 36)
format_content(slide.placeholders[1].text_frame, [
    "• Challenge: Extracting actionable insights from vast unstructured text data.",
    "• Gap: Traditional manual analysis is highly time-consuming, costly, and prone to human error.",
    "• Need: A robust, automated machine learning system to accurately and efficiently classify text reviews into positive or negative sentiments."
])

# Slide 4: Objectives
slide = prs.slides.add_slide(prs.slide_layouts[1])
format_title(slide.shapes.title, "3. Objectives", 36)
format_content(slide.placeholders[1].text_frame, [
    "• Develop an accurate ML model for sentiment classification.",
    "• Compare different text representations (CountVectorizer vs. TF-IDF).",
    "• Evaluate robust classification algorithms (Logistic Regression, LinearSVC, Random Forest).",
    "• Identify the most influential words (features) for positive and negative sentiments."
])

# Slide 5: Related Work
slide = prs.slides.add_slide(prs.slide_layouts[1])
format_title(slide.shapes.title, "4. Related Work", 36)
format_content(slide.placeholders[1].text_frame, [
    "• Sentiment Analysis in E-commerce: Extensive use of ML and lexicon-based methods.",
    "• Text Representation: TF-IDF consistently outperforms simple Bag-of-Words by weighting rare, meaningful terms.",
    "• Models: Support Vector Machines (SVM) and Logistic Regression are established strong baselines for high-dimensional text data."
])

# Slide 6: Proposed Model - Data & Preprocessing
slide = prs.slides.add_slide(prs.slide_layouts[1])
format_title(slide.shapes.title, "5. Proposed Model - Data", 36)
format_content(slide.placeholders[1].text_frame, [
    "• Dataset: 'Reviews.csv' (Text reviews with sentiment labels).",
    "• Preprocessing Pipeline:",
    "  - Handling missing values and duplicates.",
    "  - Comprehensive text cleaning (lowercasing, punctuation removal).",
    "• Text Representation Strategies:",
    "  - CountVectorizer (Term Frequency).",
    "  - TF-IDF (Term Frequency-Inverse Document Frequency)."
])

# Slide 7: Proposed Model - Algorithms
slide = prs.slides.add_slide(prs.slide_layouts[1])
format_title(slide.shapes.title, "5. Proposed Model - Algorithms", 36)
format_content(slide.placeholders[1].text_frame, [
    "• Supervised ML Algorithms:",
    "  1. Logistic Regression (Baseline binary classification)",
    "  2. LinearSVC (Optimal hyperplane in high-dimensions)",
    "  3. Random Forest (Ensemble method for non-linear relations)",
    "• Evaluation Strategy: Stratified 80/20 Train-Test Split to ensure class balance."
])

# Slide 8: Results and Discussion
slide = prs.slides.add_slide(prs.slide_layouts[1])
format_title(slide.shapes.title, "6. Results and Discussion", 36)
format_content(slide.placeholders[1].text_frame, [
    "• Evaluation Metrics: Accuracy, Precision, Recall, F1-Score.",
    "• LinearSVC and Logistic Regression generally outperformed Random Forest.",
    "• TF-IDF yielded significantly better and more robust results than CountVectorizer.",
    "• Feature analysis successfully identified key sentiment drivers (e.g., 'great', 'terrible')."
])

# Slide 9: Conclusion
slide = prs.slides.add_slide(prs.slide_layouts[1])
format_title(slide.shapes.title, "7. Conclusion", 36)
format_content(slide.placeholders[1].text_frame, [
    "• We successfully engineered an automated, end-to-end sentiment analysis pipeline.",
    "• Key Finding: Linear models (Logistic Regression/SVC) combined with TF-IDF provide a highly effective solution.",
    "• Business Impact: Deployable for real-time customer feedback monitoring, enabling proactive customer service."
])

# Slide 10: References
slide = prs.slides.add_slide(prs.slide_layouts[1])
format_title(slide.shapes.title, "8. References", 36)
format_content(slide.placeholders[1].text_frame, [
    "• Pang, B., & Lee, L. (2008). Opinion mining and sentiment analysis. Foundations and Trends in Information Retrieval.",
    "• Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. JMLR."
])

prs.save('presentation_professional.pptx')
