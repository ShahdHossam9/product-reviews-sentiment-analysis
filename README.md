# Product Reviews Sentiment Analysis (Pre-Master AI & NLP Research)

Comparative supervised sentiment classification research benchmarking **Bag-of-Words (BoW)**, **TF-IDF**, and **Dense LSA/SVD Embeddings** across **Logistic Regression**, **Linear SVM (`LinearSVC`)**, and **Random Forest** on Amazon product reviews.

---

## Research Overview

- **Dataset:** Product Reviews (`Reviews.csv`) with 1–5 star ratings mapped to binary sentiment:
  - **Negative (`0`):** 1–2 stars
  - **Positive (`1`):** 4–5 stars
  - **Excluded:** 3-star neutral reviews for crisp binary polarity separation
- **Experiment Sample:** Stratified sample of **50,000 reviews** split **80% Train / 20% Test** (`40,000` / `10,000`, stratified with `random_state=42`).
- **Text Preprocessing:** Lowercasing, HTML tag stripping, non-alphabetic character filtering, whitespace normalization, and removal of ultra-short cleaned strings (`len <= 5`).

---

## Text Representations & Classifiers Evaluated

| Category | Configuration |
| :--- | :--- |
| **Bag-of-Words (BoW)** | `CountVectorizer(max_features=20_000, ngram_range=(1, 2), min_df=2, max_df=0.95, stop_words='english')` |
| **TF-IDF** | `TfidfVectorizer(max_features=20_000, ngram_range=(1, 2), sublinear_tf=True, min_df=2, max_df=0.95, stop_words='english')` |
| **Embeddings (LSA / SVD)** | 30,000-vocab TF-IDF projected via `TruncatedSVD(n_components=300)` + L2 `Normalizer` |
| **Logistic Regression** | `C=1.0`, `solver='lbfgs'`, `max_iter=1000` |
| **SVM (`LinearSVC`)** | `C=1.0`, `max_iter=2000` |
| **Random Forest** | `n_estimators=200`, `max_depth=20` |

---

## Benchmark Results (`experiment_results.csv`)

| Representation | Model | Accuracy (%) | Precision (%) | Recall (%) | F1 (%) | AUC-ROC (%) | Train Time (s) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **TF-IDF** | **SVM (LinearSVC)** | **92.70** | 94.43 | 97.07 | **95.73** | 95.04 | 0.64 |
| **BoW** | Logistic Regression | 92.61 | **94.57** | 96.80 | 95.67 | 94.11 | 1.09 |
| **TF-IDF** | Logistic Regression | 91.54 | 91.95 | 98.61 | 95.16 | **95.30** | **0.38** |
| **BoW** | SVM (LinearSVC) | 91.28 | 94.81 | 94.86 | 94.84 | 91.88 | 31.84 |
| **Embeddings** | SVM (LinearSVC) | 90.19 | 92.00 | 96.79 | 94.34 | 91.85 | 1.66 |
| **Embeddings** | Logistic Regression | 90.12 | 91.73 | 97.04 | 94.31 | 91.81 | 0.90 |
| **Embeddings** | Random Forest | 86.56 | 86.33 | 99.89 | 92.62 | 88.80 | 23.42 |
| **BoW** | Random Forest | 84.51 | 84.49 | **100.00** | 91.59 | 89.58 | 1.67 |
| **TF-IDF** | Random Forest | 84.48 | 84.47 | **100.00** | 91.58 | 90.63 | 1.63 |

### Key Findings
- **Best Overall F1 & Accuracy:** `TF-IDF + SVM (LinearSVC)` achieved **95.73% F1** and **92.70% accuracy** in **0.64s**.
- **Best Ranking / ROC-AUC & Speed:** `TF-IDF + Logistic Regression` achieved **95.30% ROC-AUC** in just **0.38s**.
- **Sparse vs. Dense Representations:** On high-dimensional n-gram product review features, linear classifiers with TF-IDF outperformed 300-dim LSA embeddings, while Random Forest benefited more from dense embeddings (+1.04% F1 over TF-IDF/BoW).

---

## Visual Results

| F1 Heatmap | ROC Curves |
| :---: | :---: |
| ![F1 Heatmap](./figures/heatmap_f1.png) | ![ROC Curves](./figures/roc_curves.png) |

| Confusion Matrices | Feature Importance |
| :---: | :---: |
| ![Confusion Matrices](./figures/confusion_matrices.png) | ![Feature Importance](./figures/feature_importance.png) |

---

## Repository Structure

```text
product-reviews-sentiment-analysis/
├── README.md
├── pre_master_code.py            # Complete reproducible preprocessing, training & evaluation pipeline
├── sentiment_analysis.ipynb      # Interactive Jupyter Notebook with visual outputs
├── experiment_results.csv        # Exported benchmark metrics across all 9 experiments
├── requirements.txt              # Python dependencies
├── figures/                      # Class distribution, ROC curves, confusion matrices, heatmaps & feature weights
└── docs/
    ├── Thesis_Report_Final.docx  # Final Pre-Master research report
    └── Presentation_Final.pptx   # Final research presentation slides
```

---

## How to Run

```bash
pip install -r requirements.txt
# Place Reviews.csv in the repository root, then run:
python pre_master_code.py
```
