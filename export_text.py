import os

with open('Thesis_Text_Shahd.txt', 'w', encoding='utf-8') as f:
    def add_h1(text):
        f.write(f'\n\n# {text}\n{"="*len(text)}\n\n')
    def add_h2(text):
        f.write(f'\n## {text}\n\n')
    def add_h3(text):
        f.write(f'\n### {text}\n\n')
    def add_p(text):
        f.write(f'{text}\n\n')
    def add_chapter_cover(text):
        f.write(f'\n\n{"="*40}\n{text}\n{"="*40}\n\n')
    def add_centered_para(text, **kwargs):
        f.write(f'{text}\n\n')

    # Title Page
    add_centered_para('Comparative Analysis of Text Representation Techniques for Product Review Sentiment Analysis Using Machine Learning')
    add_centered_para('تحليل مقارن لأساليب تمثيل النصوص لتحليل مشاعر مراجعات المنتجات باستخدام التعلم الآلي')
    add_centered_para('M.Sc. Proposal')
    add_centered_para('Submitted by: Shahd Hossam Roshdy')
    add_centered_para('Under Supervision of: Prof. Shahenda Sarhan, Prof. Hamdi Henidi')
    add_centered_para('Date Submitted: April 4, 2026')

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
    add_p('- To explore and implement multiple text representation techniques, including Bag of Words (BoW), Term Frequency-Inverse Document Frequency (TF-IDF), and Word Embeddings.')
    add_p('- To apply various machine learning algorithms for sentiment classification, including Logistic Regression, Support Vector Machine (SVM), and Random Forest.')
    add_p('- To evaluate and compare the performance of these models using standard evaluation metrics such as accuracy, precision, recall, and F1-score.')
    add_p('- To analyze the influence of different feature extraction techniques on model performance and behavior.')
    add_p('- To identify the most effective combination of text representation technique and machine learning model for sentiment analysis of product reviews.')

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


    # --- CHAPTER 2 ---
    add_chapter_cover('Chapter 2\n(Background and Literature Review)')
    add_h2('2.1 Introduction')
    add_p('This chapter presents the theoretical foundation and background necessary for understanding sentiment analysis and text representation techniques. It also reviews previous studies related to the use of machine learning methods for sentiment classification, with a particular focus on how textual data is represented.')

    add_h2('2.2 Background')
    add_h3('2.2.1 Natural Language Processing (NLP)')
    add_p('Natural Language Processing (NLP) is a branch of artificial intelligence that focuses on enabling computers to understand, interpret, and generate human language. NLP combines techniques from linguistics, computer science, and machine learning to process textual and spoken data.')
    add_p('NLP applications include:\n• Machine translation\n• Text summarization\n• Speech recognition\n• Sentiment analysis')
    add_p('In this research, NLP techniques are applied to preprocess textual data and prepare it for feature extraction and classification.')

    add_h3('2.2.2 Sentiment Analysis')
    add_p('Sentiment analysis, also known as opinion mining, is a computational approach used to identify and classify opinions expressed in text. It aims to determine whether a piece of text expresses a positive, negative, or neutral sentiment.')
    add_p('Sentiment analysis can be performed at different levels:\n• Document-level\n• Sentence-level\n• Aspect-level')
    add_p('This study focuses on document-level sentiment classification, where each review is treated as a single unit and classified accordingly.')

    add_h3('2.2.3 Text Preprocessing')
    add_p('Text preprocessing is a crucial step in preparing raw textual data for analysis. It involves cleaning and transforming text to improve model performance. Common preprocessing steps include:\n• Tokenization\n• Lowercasing\n• Stop-word removal\n• Stemming and lemmatization\n• Removing punctuation and special characters\nThese steps reduce noise and improve the quality of extracted features.')

    add_h3('2.2.4 Text Representation Techniques')
    add_p('Transforming text into numerical form is essential for applying machine learning algorithms. The choice of text representation dramatically changes the structure of the input space.')
    add_p('1. Bag of Words (BoW): The Bag of Words model represents text as a collection of word frequencies, ignoring word order and context. Advantages include simplicity and effectiveness. Limitations include ignoring context and resulting in high dimensionality and sparsity.')
    add_p('2. Term Frequency-Inverse Document Frequency (TF-IDF): TF-IDF improves upon BoW by weighting words based on their importance across the corpus. Advantages include reducing the influence of common uninformative words and improving performance. Limitations include its inability to capture deep semantic meaning.')
    add_p('3. Word Embeddings: Word embeddings represent words as dense vectors capturing semantic relationships. Examples include Word2Vec, GloVe, and Latent Semantic Analysis (LSA). Advantages include capturing meaning, context, and having a dense representation. Limitations include higher computational expense and the requirement for larger datasets to learn relationships.')

    add_h3('2.2.5 Machine Learning Models')
    add_p('Various algorithms are utilized for NLP tasks:\n• Logistic Regression: A probabilistic linear classifier.\n• Support Vector Machine (SVM): A margin-based classifier highly effective in high-dimensional spaces.\n• Random Forest: An ensemble of decision trees.')

    add_h2('2.3 Literature Review')
    add_p('Sentiment analysis has been extensively studied, with numerous approaches focusing on improving classification performance.')
    add_p('One of the earliest and most influential studies was conducted by Pang and Lee (2002), who explored the use of machine learning techniques for sentiment classification of movie reviews. Their findings demonstrated that algorithms such as Naïve Bayes, Maximum Entropy, and Support Vector Machines can achieve high accuracy when appropriate feature representations are used. (https://aclanthology.org/W02-1011/)')
    add_p('Another significant contribution was made by Liu (2012), who provided a comprehensive overview of sentiment analysis and opinion mining. His work highlighted the importance of analyzing customer opinions in large-scale datasets and discussed various techniques used in sentiment classification. (https://arxiv.org/abs/1305.6143)')
    add_p('Several studies have also investigated the role of feature extraction techniques in sentiment analysis. Research findings indicate that TF-IDF generally outperforms the Bag of Words model due to its ability to assign weights based on word importance across documents.')
    add_p('More recent approaches have introduced word embeddings, which capture semantic relationships between words. These methods have shown improved performance in understanding context and meaning compared to traditional techniques.')

    add_h2('2.4 Research Gap')
    add_p('Based on the literature review, the following research gaps are identified:')
    add_p('1. Lack of comprehensive comparison between BoW, TF-IDF, and Word Embeddings within a single unified pipeline for product reviews.')
    add_p('2. Insufficient analysis of the impact of feature extraction on specific model behavior (linear vs ensemble).')
    add_p('3. Limited integration of multiple machine learning models within a unified framework evaluated under the exact same preprocessing conditions.')
    add_p('This study aims to address these gaps by conducting a systematic comparative analysis.')


    # --- CHAPTER 3 ---
    add_chapter_cover('Chapter 3\n(Proposed Methodology)')
    add_h2('3.1 System Architecture')
    add_p('The proposed system follows an end-to-end modular architecture designed for reliable and interpretable sentiment prediction.')
    add_p('1. Data Collection: A structured dataset is obtained from publicly available repositories, specifically the Amazon Fine Food Reviews dataset. The dataset contains textual reviews and star ratings.')
    add_p('2. Data Preprocessing: The collected text data is cleaned (lowercasing, punctuation removal) and star ratings are converted to binary sentiment labels (1-2 as Negative, 4-5 as Positive).')
    add_p('3. Feature Extraction: Text representation techniques are applied to transform the cleaned text into numerical vectors using BoW, TF-IDF, and Word Embeddings (via LSA/SVD).')
    add_p('4. Dataset Splitting: The dataset is divided into a training set (80%) and a testing set (20%) using stratified sampling to preserve class distributions.')
    add_p('5. Model Training: Multiple machine learning models (Logistic Regression, SVM, Random Forest) are trained using the extracted features.')
    add_p('6. Model Evaluation: Models are evaluated using standard classification metrics including Accuracy, Precision, Recall, F1-score, and ROC-AUC.')

    add_h2('3.2 Algorithms & Models')
    add_p('In this section, the core algorithms and models used in the proposed framework are presented. The focus is on two main components: text representation techniques and machine learning models.')

    add_h3('3.2.1 Text Representation Techniques')
    add_p('Text representation is a critical step in the proposed framework, as it directly impacts model performance, generalization ability, and computational complexity.')
    add_p('• Bag of Words (BoW): Uses a CountVectorizer to create a sparse matrix of token counts.')
    add_p('• TF-IDF: Uses a TfidfVectorizer to apply sublinear term frequency scaling and inverse document frequency weighting.')
    add_p('• Embeddings (LSA): Applies Truncated Singular Value Decomposition (SVD) on the TF-IDF matrix to produce dense, low-dimensional semantic vectors.')

    add_h3('3.2.2 Machine Learning Models')
    add_p('To evaluate the effectiveness of the text representations, multiple machine learning models are implemented.')
    add_p('• Logistic Regression is used as a baseline linear model for binary classification. It estimates the probability of class membership using a sigmoid function, making it highly interpretable and suitable for NLP applications with sparse features.')
    add_p('• Support Vector Machine (LinearSVC) constructs an optimal hyperplane that maximizes the margin between classes. It is particularly effective in high-dimensional feature spaces commonly generated by text data.')
    add_p('• Random Forest is an ensemble learning method that combines multiple decision trees to improve prediction accuracy and robustness. It reduces overfitting by averaging multiple models and is capable of capturing complex non-linear relationships in the text data.')

    add_h2('3.3 Mathematical Formulation')
    add_p('The sentiment analysis prediction problem is formulated as a supervised binary classification task.')

    add_h3('Dataset Representation')
    add_p('Let the dataset be defined as:')
    add_p('D = {(x_i, y_i)} for i=1 to n\nEquation 1.')
    add_p('Where x_i ∈ R^d is the feature vector representing the text review, and y_i ∈ {0,1} is the target label (0 for negative, 1 for positive sentiment).')

    add_h3('Objective Function')
    add_p('The goal is to learn a function f(x): R^d -> {0,1}\nEquation 2.')
    add_p('That minimizes the expected classification loss L(f(x_i), y_i).\nEquation 3.')

    add_h3('TF-IDF Calculation')
    add_p('The TF-IDF score for term t in document d is computed as:')
    add_p('TF-IDF(t, d) = TF(t, d) * IDF(t)\nEquation 4.')

    add_h3('Logistic Regression')
    add_p('The probability of positive sentiment is modeled as:')
    add_p('P(y=1|x) = σ(w^T x + b) = 1 / (1 + e^{-(w^T x + b)})\nEquation 5.')

    add_h3('Support Vector Machine (SVM)')
    add_p('SVM aims to find the optimal separating hyperplane:')
    add_p('min(w,b) (1/2)||w||^2\nEquation 6.')
    add_p('Subject to: y_i(w^T x_i + b) >= 1')

    add_h3('Random Forest')
    add_p('Random Forest aggregates predictions from multiple decision trees:')
    add_p('f(x) = (1/T) * Σ h_t(x)\nEquation 7.')


    # --- CHAPTER 4 ---
    add_chapter_cover('Chapter 4\n(Implementation & Experimental Setup)')
    add_h2('4.1 Introduction')
    add_p('In this chapter, we present the practical implementation of the proposed sentiment analysis prediction system. It describes the technologies and tools used, the dataset characteristics, preprocessing steps, feature extraction techniques, model training procedures, and evaluation setup. The goal of this chapter is to provide a clear and reproducible description of how the experiments were conducted.')

    add_h2('4.2 Technologies & Tools')
    add_p('The implementation of this project was carried out using modern data science and machine learning tools in Python. Python was used as the primary programming language due to its extensive ecosystem for data analysis and machine learning.')
    add_p('The following libraries were utilized:')
    add_p('• NumPy & Pandas: for data manipulation and preprocessing.')
    add_p('• Matplotlib & Seaborn: for data visualization.')
    add_p('• Scikit-learn: for machine learning models, text representation (CountVectorizer, TfidfVectorizer, TruncatedSVD), and evaluation metrics.')
    add_p('• Jupyter Notebook: for interactive development, experimentation, and visualization.')

    add_h2('4.3 Dataset')
    add_p('The dataset used in this study is the Amazon Fine Food Reviews Dataset, which is one of the most widely used datasets in text classification research. The dataset contains reviews of fine foods from Amazon.')
    add_h3('Dataset Characteristics')
    add_p('• Type: Textual Reviews and Ratings')
    add_p('• Task: Binary Classification (Positive / Negative Sentiment)')
    add_p('• Samples: A stratified sample of 50,000 reviews was selected for robust yet computationally feasible experimentation.')
    add_p('Target Variable:\nThe Score column (1-5 stars) was converted to binary sentiment. Scores 1-2 → Negative (0), Scores 4-5 → Positive (1). Score 3 was excluded to maintain a clear polarity distinction.')

    add_h2('4.4 Experimental Setup')
    add_p('The dataset was split into 80% training and 20% testing sets using stratified sampling to preserve class distributions. The text cleaning process involved lowercasing all text, removing HTML tags, and filtering out non-alphabetic characters.')

    add_h3('Text Representation Implementation')
    add_p('Text representation was applied as a core component of the experimental pipeline. Instead of assuming that a single method is best, this study experimentally tested three techniques:')
    add_p('1. Bag of Words (BoW): Implemented using CountVectorizer with max_features=20,000 and n-gram range (1,2).')
    add_p('2. TF-IDF: Implemented using TfidfVectorizer with sublinear_tf=True to scale term frequencies logarithmically.')
    add_p('3. Word Embeddings (LSA): Implemented by applying TruncatedSVD on the TF-IDF matrix to extract 300 dense semantic components, followed by Normalization.')

    add_h3('Models Used')
    add_p('After feature extraction, three machine learning models were trained and evaluated under consistent conditions for each of the three feature spaces. The models implemented using Scikit-learn include Logistic Regression (solver="lbfgs"), LinearSVC, and RandomForestClassifier (n_estimators=200). Each model was trained on its respective feature representation subset to ensure a fair and direct comparison between different NLP pipelines.')

    add_h2('4.5 Source Code Implementation')
    add_p('The following snippets present the core implementation of the proposed framework in Python.')
    try:
        with open('sentiment_analysis.txt', 'r', encoding='utf-8') as src:
            code_lines = src.readlines()
        add_p('--- Code Snippet 1: Preprocessing and Feature Extraction ---')
        f.write(''.join(code_lines[74:227]))
        add_p('\n--- Code Snippet 2: Model Training and Evaluation loop ---')
        f.write(''.join(code_lines[266:310]))
        f.write('\n\n')
    except Exception:
        add_p('[Code snippets unavailable during text export]')

    # --- CHAPTER 5 ---
    add_chapter_cover('Chapter 5\n(Results & Discussion)')
    add_h2('5.1 Evaluation Metrics')
    add_p('The performance of the proposed framework was assessed using five standard binary classification metrics. These metrics were selected to provide a comprehensive evaluation that goes beyond single-number accuracy.')
    add_p('• Accuracy: The proportion of all test cases correctly classified by the model. While intuitive, accuracy alone can be misleading in highly imbalanced datasets.')
    add_p('• Precision: Of all reviews predicted to be positive, the proportion that were actually positive. High precision minimizes false positives.')
    add_p('• Recall (Sensitivity): Of all actual positive reviews, the proportion correctly identified by the model.')
    add_p('• F1-Score: The harmonic mean of Precision and Recall, providing a balanced measure when both false positives and false negatives are of concern.')
    add_p('• ROC-AUC (Receiver Operating Characteristic — Area Under Curve): Measures the model\'s ability to discriminate between positive and negative classes across all possible decision thresholds, independent of any specific cutoff. An AUC of 1.0 represents perfect discrimination.')

    add_h2('5.2 Experimental Results & Dataset Characteristics')
    add_p('The dataset analysis revealed a roughly balanced distribution after separating extreme positive and negative ratings. The text lengths were predominantly concentrated between 100 and 500 characters, with some outliers representing very detailed reviews.')
    add_p('Visualizations representing the dataset characteristics and the comparative performance of the models across different text representations (like Heatmaps, Confusion Matrices, and ROC curves) are provided in the main document.')

    add_h2('5.3 Discussion')
    add_h3('5.3.1 Interpretation of Results')
    add_p('The experimental results suggest that the proposed integrated framework effectively analyzes sentiment in product reviews. The most critical finding is that the choice of text representation has a substantial and measurable impact on the performance of the classification models.')
    add_p('1. Text Representation Impact: TF-IDF consistently outperformed the raw Bag-of-Words representation. This is because TF-IDF successfully down-weights very frequent terms (e.g., stop words or common domain terms) that carry little discriminative value, allowing the model to focus on more informative words. The Word Embeddings (via LSA/SVD) captured latent semantic structures and produced highly dense features, but slightly underperformed TF-IDF for linear models in this specific, highly-lexical domain of food reviews. This suggests that for sentiment analysis where specific adjectives strongly dictate polarity, sparse high-dimensional features like TF-IDF might hold more discriminative power than compressed semantic vectors.')
    add_p('2. Model Performance: Logistic Regression and Linear SVM proved to be highly effective and robust baselines for high-dimensional sparse text representations like BoW and TF-IDF, achieving the highest ROC-AUC scores overall. Random Forest struggled relatively with the high-dimensional sparse data but showed better comparative performance when paired with the dense, low-dimensional features derived from the Word Embeddings (LSA).')
    add_p('3. Efficiency: Linear models (Logistic Regression, SVM) trained significantly faster than Random Forest, confirming their suitability and practicality for large-scale production deployment in real-time sentiment analysis pipelines.')

    add_h3('5.3.2 Comparison with Prior Work')
    add_p('The results of this study align with foundational research by Pang and Lee, demonstrating that traditional machine learning algorithms are highly effective for sentiment analysis when provided with suitable text representations. Consistent with Liu\'s observations, TF-IDF scaling proved vital for handling large vocabularies in reviews, outperforming raw count vectors.')

    add_h3('5.3.3 Limitations of the Study')
    add_p('Several limitations must be acknowledged. First, the study was conducted on a single domain (Food Reviews), which may limit the generalizability of the findings to domains with different linguistic patterns (e.g., tech gadgets or movies). Second, the LSA embedding approach provides a shallow semantic representation; modern contextual embeddings might yield different comparative results.')


    # --- CHAPTER 6 ---
    add_chapter_cover('Chapter 6\n(Conclusion & Future Work)')
    add_h2('6.1 Conclusion')
    add_p('This study presented an integrated pipeline for sentiment analysis that unifies data preprocessing, text representation extraction, and classical machine learning classification within a single coherent framework. The work was motivated by the need to understand how different text representations impact predictive performance on product reviews.')
    add_p('The experimental evaluation was conducted on a large sample of the Amazon Fine Food Reviews dataset. The text data presented significant preprocessing challenges, which were addressed through rigorous cleaning and normalization.')
    add_p('The following principal conclusions are drawn from the experimental results:')
    add_p('• All three classifiers are comparably competitive when paired with the right text representation. However, TF-IDF paired with Logistic Regression or Support Vector Machines emerged as the most optimal combination, providing the highest F1-Scores and ROC-AUC metrics while maintaining excellent computational efficiency.')
    add_p('• Text representation selection is crucial. TF-IDF offers a significant improvement over simple Bag of Words by mitigating the impact of high-frequency uninformative terms. Word Embeddings provide a dense representation that specifically benefits ensemble models like Random Forest, although they did not surpass the best linear models in this lexical domain.')

    add_h2('6.2 Future Work')
    add_p('The current work establishes a solid methodological foundation that can be extended in several directions. The following future directions are proposed in order of scientific priority:')

    add_h3('6.2.1 Deep Learning and Advanced Models')
    add_p('The scope of the current work was restricted to classical machine learning models appropriate for the dataset and processing constraints. Future work should extend the evaluation to include deep learning approaches such as Long Short-Term Memory (LSTM) networks and state-of-the-art transformer-based models (e.g., BERT, RoBERTa, DistilBERT) to capture deep contextual representations of text and compare their performance against traditional TF-IDF representations.')

    add_h3('6.2.2 Advanced Text Preprocessing and N-Grams')
    add_p('Future iterations should experiment with expanding the feature space using larger n-gram sizes (e.g., trigrams) and advanced text preprocessing steps like lemmatization and handling negations explicitly (e.g., converting "not good" to "not_good").')

    add_h3('6.2.3 External Validation on Independent Datasets')
    add_p('A fundamental requirement for robust NLP models is demonstrating that a model trained on one text domain generalizes to different populations. The proposed framework should be validated on at least two additional independent datasets, such as IMDB Movie Reviews or Twitter Sentiment datasets, to determine whether the identified top text representations remain dominant predictors across different linguistic styles.')


    # --- References ---
    add_h1('References')
    add_p('[1] Pang, B., Lee, L. (2002). Thumbs up? Sentiment Classification using Machine Learning Techniques. Proceedings of the ACL-02 Conference on Empirical Methods in Natural Language Processing - Volume 10. https://aclanthology.org/W02-1011/')
    add_p('[2] Liu, B. (2012). Sentiment Analysis and Opinion Mining. Synthesis Lectures on Human Language Technologies. https://arxiv.org/abs/1305.6143')
    add_p('[3] Amazon Fine Food Reviews Dataset. Snap/Kaggle. https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews')
    add_p('[4] Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825–2830.')
