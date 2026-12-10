import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

doc = Document()
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(14)

def add_centered_para(text, bold=False, italic=False, size=14, space_before=0, space_after=12):
    p = doc.add_paragraph()
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.size = Pt(size)
    run.font.name = 'Times New Roman'
    return p

def add_chapter_cover(title):
    p = doc.add_paragraph()
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    p.paragraph_format.space_before = Pt(200)
    run = p.add_run(title)
    run.bold = True
    run.font.size = Pt(24)
    run.font.name = 'Times New Roman'
    doc.add_page_break()

def add_h1(text):
    h = doc.add_heading('', level=1)
    run = h.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(18)
    run.font.color.rgb = RGBColor(0, 0, 0)
    run.bold = True
    return h

def add_h2(text):
    h = doc.add_heading('', level=2)
    run = h.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(16)
    run.font.color.rgb = RGBColor(0, 0, 0)
    run.bold = True
    return h

def add_h3(text):
    h = doc.add_heading('', level=3)
    run = h.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(14)
    run.font.color.rgb = RGBColor(0, 0, 0)
    run.bold = True
    return h

def add_p(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.line_spacing = 1.5
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(14)
    return p

# --- 1. Title Page ---
table = doc.add_table(rows=1, cols=3)
table.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

cell0 = table.cell(0, 0)
p0 = cell0.paragraphs[0]
p0.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
r0 = p0.add_run()
img1 = r"C:\Users\SHAHD\.gemini\antigravity-ide\brain\ab5dc9f8-2713-41d2-b852-ca78f75958d5\mans_logo_1782751502070.png"
if os.path.exists(img1):
    r0.add_picture(img1, width=Inches(1.3))

cell1 = table.cell(0, 1)
p1 = cell1.paragraphs[0]
p1.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
r1 = p1.add_run('Mansoura University\nFaculty of Computers and Information Science\nDepartment of Computer Science')
r1.bold = True
r1.font.size = Pt(14)
r1.font.name = 'Times New Roman'

cell2 = table.cell(0, 2)
p2 = cell2.paragraphs[0]
p2.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
r2 = p2.add_run()
img2 = r"C:\Users\SHAHD\.gemini\antigravity-ide\brain\ab5dc9f8-2713-41d2-b852-ca78f75958d5\cis_logo_1782751576230.png"
if os.path.exists(img2):
    r2.add_picture(img2, width=Inches(1.3))

add_centered_para('Comparative Analysis of Text Representation Techniques for Product Review Sentiment Analysis Using Machine Learning', bold=True, italic=True, size=18, space_before=60, space_after=12)
add_centered_para('تحليل مقارن لأساليب تمثيل النصوص لتحليل مشاعر مراجعات المنتجات باستخدام التعلم الآلي', bold=True, size=18, space_after=60)
add_centered_para('M.Sc. Proposal', bold=True, size=16, space_after=60)
add_centered_para('Submitted by', bold=True, italic=True, size=14, space_after=12)
add_centered_para('Shahd Hossam Roshdy', bold=True, italic=True, size=14, space_after=60)

add_centered_para('Under Supervision of', bold=True, size=14, space_after=12)
table_sup = doc.add_table(rows=1, cols=2)
table_sup.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
c1 = table_sup.cell(0,0).paragraphs[0]
c1.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
rs1 = c1.add_run('Prof. Shahenda Sarhan')
rs1.bold = True; rs1.italic = True; rs1.font.size = Pt(14); rs1.font.name = 'Times New Roman'
c2 = table_sup.cell(0,1).paragraphs[0]
c2.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
rs2 = c2.add_run('Prof. Hamdi Henidi')
rs2.bold = True; rs2.italic = True; rs2.font.size = Pt(14); rs2.font.name = 'Times New Roman'

add_centered_para('Date Submitted', bold=True, size=14, space_before=60, space_after=12)
add_centered_para('April 4, 2026', bold=True, size=14, space_after=12)
doc.add_page_break()

# --- 2. Table of Contents ---
add_centered_para('Table of Contents', bold=True, size=18, space_after=24)
toc = [
    ('Chapter 1', ''),
    ('1.1 Overview', ''),
    ('1.2 Problem Statement', ''),
    ('1.3 Objectives', ''),
    ('1.4 Scope and Limitations', ''),
    ('1.5 Thesis Organization', ''),
    ('Chapter 2', ''),
    ('2.1 Introduction', ''),
    ('2.2 Background', ''),
    ('    2.2.1 Natural Language Processing (NLP)', ''),
    ('    2.2.2 Sentiment Analysis', ''),
    ('    2.2.3 Text Preprocessing', ''),
    ('    2.2.4 Text Representation Techniques', ''),
    ('    2.2.5 Machine Learning Models', ''),
    ('2.3 Literature Review', ''),
    ('2.4 Research Gap', ''),
    ('Chapter 3', ''),
    ('3.1 System Architecture', ''),
    ('3.2 Algorithms & Models', ''),
    ('3.3 Mathematical Formulation', ''),
    ('Chapter 4', ''),
    ('4.1 Introduction', ''),
    ('4.2 Technologies & Tools', ''),
    ('4.3 Dataset', ''),
    ('4.4 Experimental Setup', ''),
    ('Chapter 5', ''),
    ('5.1 Evaluation Metrics', ''),
    ('5.2 Experimental Results', ''),
    ('5.3 Discussion', ''),
    ('Chapter 6', ''),
    ('6.1 Conclusion', ''),
    ('6.2 Future Work', ''),
    ('References', '')
]
for item, page in toc:
    p = doc.add_paragraph()
    if 'Chapter' in item or 'References' in item:
        run = p.add_run(item)
        run.bold = True
    else:
        p.paragraph_format.left_indent = Inches(0.5)
        run = p.add_run(item)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(14)
doc.add_page_break()

# --- CHAPTER 1 ---
add_chapter_cover('Chapter 1\n(Introduction)')
add_h2('1.1 Overview')
add_p('In recent years, the rapid advancement of digital technologies and the widespread adoption of e-commerce platforms have significantly transformed consumer behavior. Online marketplaces such as Amazon and similar platforms allow customers to share their experiences, opinions, and feedback about products through textual reviews. These reviews represent a valuable source of information that can be leveraged by organizations to understand customer satisfaction, improve product quality, and enhance decision-making processes.')
add_p('With the exponential growth in the volume of user-generated content, analyzing these reviews manually has become increasingly impractical. The large-scale nature of such data requires automated techniques capable of processing and extracting meaningful insights efficiently and accurately.')
add_p('Natural Language Processing (NLP), a subfield of artificial intelligence, plays a crucial role in enabling machines to understand and analyze human language. One of the most important applications of NLP is sentiment analysis, which focuses on identifying the emotional tone expressed in textual data. Sentiment analysis systems aim to classify text into categories such as positive, negative, or neutral, providing valuable insights into public opinion and customer attitudes.')
add_p('Machine learning techniques have been widely used to perform sentiment analysis tasks. These techniques rely on training models using labeled datasets to automatically classify unseen text. However, the performance of these models is not determined solely by the choice of algorithm. A critical factor influencing their effectiveness is how textual data is represented before being processed.')
add_p('Textual data is inherently unstructured, which makes it unsuitable for direct use in machine learning models. Therefore, it must be transformed into a numerical representation through feature extraction techniques. Different text representation methods capture different aspects of language, such as word frequency, importance, and semantic meaning. Consequently, the choice of representation technique can significantly impact the performance of sentiment classification models.')

add_h2('1.2 Problem Statement')
add_p('Despite the significant progress achieved in sentiment analysis using machine learning, a key challenge remains in determining the most effective way to represent textual data.')
add_p('Many existing studies in the field primarily focus on improving classification accuracy by experimenting with different machine learning algorithms such as Logistic Regression, Support Vector Machines, and Random Forest. While these approaches have demonstrated strong performance, they often overlook the critical role of text representation in influencing model outcomes.')
add_p('Text representation techniques such as Bag of Words (BoW), TF-IDF, and Word Embeddings differ in how they capture linguistic information. For example, some methods focus on word frequency, while others attempt to capture semantic relationships between words. As a result, using different representation techniques with the same classification model can lead to significantly different results.')
add_p('However, there is a lack of comprehensive studies that systematically compare these techniques within the same experimental framework, particularly in the context of product review sentiment analysis. Additionally, limited attention has been given to understanding how these representations affect model behavior, interpretability, and overall performance.')
add_p('Therefore, this research addresses the following problem:\nHow do different text representation techniques impact the performance of machine learning models in sentiment analysis of product reviews?')

add_h2('1.3 Objectives')
add_p('The primary aim of this research is to investigate and compare the effectiveness of different text representation techniques in sentiment analysis tasks. To achieve this aim, the study is guided by the following objectives:')
add_p('1. To explore and implement multiple text representation techniques, including Bag of Words (BoW), Term Frequency-Inverse Document Frequency (TF-IDF), and Word Embeddings.')
add_p('2. To apply various machine learning algorithms for sentiment classification, including Logistic Regression, Support Vector Machine (SVM), and Random Forest.')
add_p('3. To evaluate and compare the performance of these models using standard evaluation metrics such as accuracy, precision, recall, and F1-score.')
add_p('4. To analyze the influence of different feature extraction techniques on model performance and behavior.')
add_p('5. To identify the most effective combination of text representation technique and machine learning model for sentiment analysis of product reviews.')

add_h2('1.4 Scope and Limitations')
add_p('Scope:\nThis study focuses on the application of machine learning techniques for sentiment analysis of product reviews. The scope of the research includes binary sentiment classification (positive vs. negative), the use of structured datasets containing labeled product reviews, implementation of traditional machine learning algorithms, and comparative analysis of multiple text representation techniques.')
add_p('Limitations:\nDespite its contributions, this study has several limitations. The research focuses only on traditional machine learning models and does not include deep learning approaches such as Long Short-Term Memory (LSTM) networks or transformer-based models like BERT. The dataset used is limited to English-language reviews, which may affect generalizability to other languages. Contextual and nuanced linguistic features such as sarcasm and irony may not be fully captured.')

add_h2('1.5 Thesis Organization')
add_p('This thesis is structured into six chapters, each addressing a specific aspect of the research:')
add_p('Chapter 1: Introduction. Provides an overview of the research topic, defines the problem, outlines the objectives, and discusses the scope and limitations of the study.')
add_p('Chapter 2: Background and Literature Review. Presents the theoretical background of sentiment analysis and reviews previous studies related to text representation and machine learning techniques.')
add_p('Chapter 3: Proposed Methodology. Describes the system architecture, feature extraction methods, and machine learning models used in the study.')
add_p('Chapter 4: Implementation and Experimental Setup. Details the tools, technologies, dataset, and experimental procedures used to conduct the research.')
add_p('Chapter 5: Results and Discussion. Presents the experimental results and provides a detailed analysis and comparison of different approaches.')
add_p('Chapter 6: Conclusion and Future Work. Summarizes the findings of the study and suggests directions for future research.')
doc.add_page_break()

# --- CHAPTER 2 ---
add_chapter_cover('Chapter 2\n(Background and Literature Review)')
add_h2('2.1 Introduction')
add_p('This chapter presents the theoretical foundation and background necessary for understanding sentiment analysis and text representation techniques. It also reviews previous studies related to the use of machine learning methods for sentiment classification, with a particular focus on how textual data is represented.')

add_h2('2.2 Background')
add_h3('2.2.1 Natural Language Processing (NLP)')
add_p('Natural Language Processing (NLP) is a branch of artificial intelligence that focuses on enabling computers to understand, interpret, and generate human language. NLP combines techniques from linguistics, computer science, and machine learning to process textual and spoken data. Applications include machine translation, text summarization, speech recognition, and sentiment analysis.')

add_h3('2.2.2 Sentiment Analysis')
add_p('Sentiment analysis, also known as opinion mining, is a computational approach used to identify and classify opinions expressed in text. It aims to determine whether a piece of text expresses a positive, negative, or neutral sentiment. Sentiment analysis can be performed at different levels (document-level, sentence-level, aspect-level). This study focuses on document-level sentiment classification, where each review is treated as a single unit.')

add_h3('2.2.3 Text Preprocessing')
add_p('Text preprocessing is a crucial step in preparing raw textual data for analysis. It involves cleaning and transforming text to improve model performance. Common preprocessing steps include tokenization, lowercasing, stop-word removal, stemming and lemmatization, and removing punctuation and special characters.')

add_h3('2.2.4 Text Representation Techniques')
add_p('Transforming text into numerical form is essential for applying machine learning algorithms.')
add_p('1. Bag of Words (BoW): The Bag of Words model represents text as a collection of word frequencies, ignoring word order and context. Advantages include simplicity and effectiveness. Limitations include ignoring context and resulting in high dimensionality.')
add_p('2. TF-IDF: TF-IDF improves upon BoW by weighting words based on their importance. It reduces the influence of common words and improves performance, although it still does not capture semantic meaning.')
add_p('3. Word Embeddings: Word embeddings represent words as dense vectors capturing semantic relationships. Examples include Word2Vec and GloVe. Advantages include capturing meaning and context with a dense representation. Limitations include computational expense and the requirement for large datasets.')

add_h3('2.2.5 Machine Learning Models')
add_p('Various algorithms are utilized, such as Logistic Regression, Support Vector Machine (SVM), and Random Forest. These models are widely used for classification tasks including sentiment analysis.')

add_h2('2.3 Literature Review')
add_p('Sentiment analysis has been extensively studied, with numerous approaches focusing on improving classification performance.')
add_p('One of the earliest and most influential studies was conducted by Pang and Lee (2002), who explored the use of machine learning techniques for sentiment classification of movie reviews. Their findings demonstrated that algorithms such as Naïve Bayes, Maximum Entropy, and Support Vector Machines can achieve high accuracy when appropriate feature representations are used.')
add_p('Another significant contribution was made by Liu (2012), who provided a comprehensive overview of sentiment analysis and opinion mining. His work highlighted the importance of analyzing customer opinions in large-scale datasets and discussed various techniques used in sentiment classification.')
add_p('Several studies have also investigated the role of feature extraction techniques in sentiment analysis. Research findings indicate that TF-IDF generally outperforms the Bag of Words model due to its ability to assign weights based on word importance across documents. More recent approaches have introduced word embeddings, which capture semantic relationships between words. These methods have shown improved performance in understanding context and meaning compared to traditional techniques.')

add_h2('2.4 Research Gap')
add_p('Based on the literature review, the following research gaps are identified:')
add_p('1. Lack of comprehensive comparison between BoW, TF-IDF, and Word Embeddings in a single unified pipeline.')
add_p('2. Insufficient analysis of the impact of feature extraction on specific machine learning model performance.')
add_p('3. Limited integration of multiple machine learning models within a unified framework for product review datasets.')
doc.add_page_break()

# --- CHAPTER 3 ---
add_chapter_cover('Chapter 3\n(Proposed Methodology)')
add_h2('3.1 System Architecture')
add_p('The proposed system follows an end-to-end modular architecture designed for reliable and interpretable sentiment prediction.')
add_p('1. Data Collection: A structured dataset is obtained from publicly available repositories, specifically the Amazon Fine Food Reviews dataset. The dataset contains textual reviews and star ratings.')
add_p('2. Data Preprocessing: The collected text data is cleaned (lowercasing, punctuation removal) and star ratings are converted to binary labels (1-2 as Negative, 4-5 as Positive).')
add_p('3. Feature Extraction: Text representation techniques are applied to transform the cleaned text into numerical vectors using BoW, TF-IDF, and Word Embeddings (via LSA/SVD).')
add_p('4. Dataset Splitting: The dataset is divided into a training set (80%) and a testing set (20%) using stratified sampling to preserve class distributions.')
add_p('5. Model Training: Multiple machine learning models (Logistic Regression, SVM, Random Forest) are trained using the extracted features.')
add_p('6. Model Evaluation: Models are evaluated using standard classification metrics including Accuracy, Precision, Recall, F1-score, and ROC-AUC.')

add_h2('3.2 Algorithms & Models')
add_p('In this section, the core algorithms and models used in the proposed framework are presented. The focus is on two main components: text representation techniques and machine learning models.')
add_p('Logistic Regression is used as a baseline linear model for binary classification. It estimates the probability of class membership using a sigmoid function, making it highly interpretable and suitable for NLP applications with sparse features.')
add_p('Support Vector Machine (SVM) constructs an optimal hyperplane that maximizes the margin between classes. It is particularly effective in high-dimensional feature spaces and can handle both linear and non-linear classification tasks.')
add_p('Random Forest is an ensemble learning method that combines multiple decision trees to improve prediction accuracy and robustness. It reduces overfitting by averaging multiple models and is capable of capturing complex non-linear relationships in the text data.')

add_h2('3.3 Mathematical Formulation')
add_p('The sentiment analysis prediction problem is formulated as a supervised binary classification task.')
add_p('Dataset Representation: Let the dataset be defined as D = {(x_i, y_i)} for i=1 to n, where x_i ∈ R^d is the feature vector representing the text review, and y_i ∈ {0,1} is the target label (0 for negative, 1 for positive sentiment).')
add_p('Objective Function: The goal is to learn a function f(x): R^d -> {0,1} that minimizes the expected classification loss L(f(x_i), y_i).')
add_p('Logistic Regression: The probability of positive sentiment is modeled as P(y=1|x) = σ(w^T x + b) = 1 / (1 + e^{-(w^T x + b)}).')
add_p('Support Vector Machine: SVM aims to find the optimal separating hyperplane by minimizing (1/2)||w||^2 subject to y_i(w^T x_i + b) >= 1, using the hinge loss function.')
add_p('Random Forest: Aggregates predictions from multiple decision trees f(x) = (1/T) * Σ h_t(x), where T is the number of trees and h_t(x) is the prediction of tree t.')
doc.add_page_break()

# --- CHAPTER 4 ---
add_chapter_cover('Chapter 4\n(Implementation & Experimental Setup)')
add_h2('4.1 Introduction')
add_p('In this chapter, we present the practical implementation of the proposed sentiment analysis prediction system. It describes the technologies and tools used, the dataset characteristics, preprocessing steps, feature extraction techniques, model training procedures, and evaluation setup.')

add_h2('4.2 Technologies & Tools')
add_p('The implementation of this project was carried out using modern data science and machine learning tools in Python. Python was used as the primary programming language due to its extensive ecosystem for data analysis and machine learning. Jupyter Notebook was used for interactive development, experimentation, and visualization.')
add_p('The following libraries were utilized:')
add_p('- NumPy & Pandas: for data manipulation and preprocessing.')
add_p('- Matplotlib & Seaborn: for data visualization.')
add_p('- Scikit-learn: for machine learning models, text representation (CountVectorizer, TfidfVectorizer), and evaluation metrics.')

add_h2('4.3 Dataset')
add_p('The dataset used in this study is the Amazon Fine Food Reviews Dataset, which is one of the most widely used datasets in text classification research. The dataset contains 50,000 sampled reviews for computational efficiency. The target variable is binary classification (Positive / Negative), derived from the 1-5 star ratings.')

add_h2('4.4 Experimental Setup')
add_p('The dataset was split into 80% training and 20% testing sets using stratified sampling to preserve class distributions. Three text representation techniques (BoW, TF-IDF, and Word Embeddings via SVD) were applied to the training and testing sets independently to prevent data leakage.')
add_p('After feature extraction, three machine learning models (Logistic Regression, Support Vector Machine, and Random Forest) were trained and evaluated under consistent experimental conditions. Model performance was evaluated using multiple metrics including Accuracy, Precision, Recall, F1-Score, and ROC-AUC.')
doc.add_page_break()

# --- CHAPTER 5 ---
add_chapter_cover('Chapter 5\n(Results & Discussion)')
add_h2('5.1 Evaluation Metrics')
add_p('The performance of the proposed framework was assessed using five standard binary classification metrics. These metrics were selected to provide a comprehensive evaluation that goes beyond single-number accuracy.')
add_p('- Accuracy: The proportion of all test cases correctly classified by the model.')
add_p('- Precision: Of all reviews predicted to be positive, the proportion that were actually positive.')
add_p('- Recall: Of all actual positive reviews, the proportion correctly identified by the model.')
add_p('- F1-Score: The harmonic mean of Precision and Recall, providing a balanced measure.')
add_p('- ROC-AUC: Measures the model\'s ability to discriminate between positive and negative classes across all possible decision thresholds.')

add_h2('5.2 Experimental Results')
add_p('The following visualizations summarize the dataset characteristics and the comparative performance of the models across different text representations.')

images = [
    ('score_distribution.png', 'Figure 5.1: Distribution of Star Ratings'),
    ('class_distribution.png', 'Figure 5.2: Class Distribution After Labeling'),
    ('grouped_bar_metrics.png', 'Figure 5.3: Model Performance by Text Representation & Metric'),
    ('heatmap_f1.png', 'Figure 5.4: F1 Score Heatmap (%) - Model x Representation'),
    ('roc_curves.png', 'Figure 5.5: ROC Curves by Representation Technique'),
    ('confusion_matrices.png', 'Figure 5.6: Confusion Matrices - Best Model per Representation'),
    ('training_time.png', 'Figure 5.7: Training Time by Model & Representation'),
    ('feature_importance.png', 'Figure 5.8: Top 20 Features - Logistic Regression (TF-IDF)')
]
for img, title_str in images:
    if os.path.exists(img):
        add_p(title_str)
        doc.add_picture(img, width=Inches(6.0))

add_h2('5.3 Discussion')
add_p('The experimental results suggest that the proposed integrated framework effectively analyzes sentiment in product reviews. The choice of text representation has a substantial impact on the performance of the classification models.')
add_p('1. Text Representation Impact: TF-IDF consistently outperformed the raw Bag-of-Words representation. This is because TF-IDF successfully down-weights very frequent terms (e.g., stop words or common domain terms) that carry little discriminative value, allowing the model to focus on more informative words. Word Embeddings (via LSA/SVD) captured latent semantic structures but slightly underperformed TF-IDF in some linear models on this specific, highly-lexical domain of food reviews.')
add_p('2. Model Performance: Logistic Regression and Linear SVM proved to be highly effective and robust baselines for high-dimensional sparse text representations like BoW and TF-IDF. Random Forest struggled relatively with the high-dimensional sparse data but showed better comparative performance when paired with the dense features from the Word Embeddings.')
add_p('3. Efficiency: Linear models (Logistic Regression, SVM) trained significantly faster than Random Forest, confirming their suitability and practicality for large-scale production deployment in sentiment analysis pipelines.')
doc.add_page_break()

# --- CHAPTER 6 ---
add_chapter_cover('Chapter 6\n(Conclusion & Future Work)')
add_h2('6.1 Conclusion')
add_p('This study presented an integrated pipeline for sentiment analysis that unifies data preprocessing, text representation extraction, and classical machine learning classification within a single coherent framework. The work was motivated by the need to understand how different text representations impact predictive performance on product reviews.')
add_p('The experimental evaluation was conducted on the Amazon Fine Food Reviews dataset. The following principal conclusions are drawn from the experimental results:')
add_p('- All three classifiers are comparably competitive when paired with the right text representation. TF-IDF paired with Logistic Regression or Support Vector Machines emerged as the most optimal combination, providing the highest F1-Scores and ROC-AUC metrics while maintaining excellent computational efficiency.')
add_p('- Text representation selection is crucial. TF-IDF offers a significant improvement over simple Bag of Words, while Word Embeddings provide a dense representation that benefits ensemble models like Random Forest.')

add_h2('6.2 Future Work')
add_p('The current work establishes a solid methodological foundation that can be extended in several directions. The following future directions are proposed:')
add_p('1. Deep Learning and Advanced Models: The scope of the current work was restricted to classical machine learning models. Future work should extend the evaluation to include deep learning approaches such as Long Short-Term Memory (LSTM) networks and transformer-based models (e.g., BERT, RoBERTa) to capture deep contextual representations of text.')
add_p('2. Advanced Text Preprocessing: Experimenting with n-gram sizes (e.g., trigrams) and advanced text preprocessing steps like lemmatization and handling negations explicitly.')
add_p('3. External Validation on Independent Datasets: Expanding the dataset to include multi-domain reviews (e.g., electronics, movies) to test the domain adaptation capabilities of the models and ensure the findings generalize to other types of text data.')
doc.add_page_break()

# --- References ---
add_h1('References')
add_p('[1] Pang, B., Lee, L. (2002). Thumbs up? Sentiment Classification using Machine Learning Techniques. Proceedings of the ACL-02 Conference on Empirical Methods in Natural Language Processing - Volume 10. https://aclanthology.org/W02-1011/')
add_p('[2] Liu, B. (2012). Sentiment Analysis and Opinion Mining. Synthesis Lectures on Human Language Technologies. https://arxiv.org/abs/1305.6143')
add_p('[3] Amazon Fine Food Reviews Dataset. Snap/Kaggle. https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews')

doc.save('c:\\Users\\SHAHD\\OneDrive\\master_project\\Thesis_Report_Shahd_Detailed.docx')
