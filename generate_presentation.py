import collections 
import collections.abc
from pptx import Presentation
from pptx.util import Inches, Pt

prs = Presentation()

# Slide 1: Title
slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
subtitle = slide.placeholders[1]
title.text = "Sentiment Analysis of Product Reviews"
subtitle.text = "A Machine Learning Approach\nBased on pre_master_code.py"

# Slide 2: Introduction
slide_layout = prs.slide_layouts[1]
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "Introduction"
content = slide.placeholders[1]
tf = content.text_frame
tf.text = "The exponential growth of e-commerce has led to a massive accumulation of customer reviews."
p = tf.add_paragraph()
p.text = "These reviews contain valuable insights into customer satisfaction and product quality."
p = tf.add_paragraph()
p.text = "Automated Sentiment Analysis helps businesses understand customer opinions at scale."

# Slide 3: Problem statement
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "Problem Statement"
content = slide.placeholders[1]
tf = content.text_frame
tf.text = "Businesses struggle to extract actionable insights from vast unstructured text data."
p = tf.add_paragraph()
p.text = "Traditional manual analysis is time-consuming, expensive, and prone to human error."
p = tf.add_paragraph()
p.text = "A robust, automated system is required to accurately classify sentiments."

# Slide 4: Objectives
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "Objectives"
content = slide.placeholders[1]
tf = content.text_frame
tf.text = "Develop a Machine Learning model to accurately classify customer review sentiment."
p = tf.add_paragraph()
p.text = "Compare text representation techniques (CountVectorizer vs. TF-IDF)."
p = tf.add_paragraph()
p.text = "Evaluate algorithms (Logistic Regression, LinearSVC, Random Forest)."
p = tf.add_paragraph()
p.text = "Identify influential words contributing to sentiments."

# Slide 5: Related Work
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "Related Work"
content = slide.placeholders[1]
tf = content.text_frame
tf.text = "Previous studies have used lexicon-based and ML approaches for sentiment classification."
p = tf.add_paragraph()
p.text = "TF-IDF traditionally outperforms simple bag-of-words models."
p = tf.add_paragraph()
p.text = "SVM and Logistic Regression are strong baselines for high-dimensional text data."

# Slide 6: Proposed Model
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "Proposed Model"
content = slide.placeholders[1]
tf = content.text_frame
tf.text = "Data: Reviews.csv, preprocessed by removing missing values and text cleaning."
p = tf.add_paragraph()
p.text = "Representations: CountVectorizer and TF-IDF."
p = tf.add_paragraph()
p.text = "Models: Logistic Regression, LinearSVC, Random Forest Classifier."
p = tf.add_paragraph()
p.text = "Evaluation: Stratified Train-Test Split (80/20) using Accuracy, Precision, Recall, F1."

# Slide 7: Results and Discussion
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "Results and Discussion"
content = slide.placeholders[1]
tf = content.text_frame
tf.text = "LinearSVC and Logistic Regression outperformed Random Forest."
p = tf.add_paragraph()
p.text = "TF-IDF representation yielded more robust results compared to CountVectorizer."
p = tf.add_paragraph()
p.text = "Feature Importance: Logistic Regression successfully identified top positive and negative terms."

# Slide 8: Conclusion
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "Conclusion"
content = slide.placeholders[1]
tf = content.text_frame
tf.text = "Successfully developed an automated pipeline for sentiment analysis of product reviews."
p = tf.add_paragraph()
p.text = "Linear models with TF-IDF provide a highly effective solution."
p = tf.add_paragraph()
p.text = "System can monitor feedback in real-time, enabling rapid responses."

# Slide 9: References
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "References"
content = slide.placeholders[1]
tf = content.text_frame
tf.text = "Pang, B., & Lee, L. (2008). Opinion mining and sentiment analysis."
p = tf.add_paragraph()
p.text = "Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python."

prs.save('presentation.pptx')
