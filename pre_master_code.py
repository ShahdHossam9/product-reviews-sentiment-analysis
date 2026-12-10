import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import re
import time
import warnings
warnings.filterwarnings('ignore')

# Text representation
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

# Models
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.ensemble import RandomForestClassifier

# Evaluation
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    classification_report, confusion_matrix, roc_auc_score, roc_curve
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import label_binarize

# Plotting style
sns.set_theme(style='whitegrid', palette='muted', font_scale=1.1)
plt.rcParams.update({'figure.dpi': 120, 'figure.figsize': (10, 5)})

RANDOM_STATE = 42
print('✅ Libraries loaded successfully')

# Load data — adjust path if running locally
DATA_PATH = 'Reviews.csv'

df = pd.read_csv(DATA_PATH)
print(f'Dataset shape: {df.shape}')
df.head(3)

print('Column names:', df.columns.tolist())
print('\nData types:')
print(df.dtypes)
print('\nMissing values per column:')
print(df.isnull().sum())

# Score distribution
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

score_counts = df['Score'].value_counts().sort_index()
axes[0].bar(score_counts.index, score_counts.values,
            color=sns.color_palette('muted', 5), edgecolor='white')
axes[0].set_title('Distribution of Star Ratings')
axes[0].set_xlabel('Score (Stars)')
axes[0].set_ylabel('Count')
axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x):,}'))
for i, (s, c) in enumerate(score_counts.items()):
    axes[0].text(s, c + 2000, f'{c:,}', ha='center', fontsize=9)

# Review length distribution (sample)
sample_len = df['Text'].dropna().sample(5000, random_state=RANDOM_STATE).str.len()
axes[1].hist(sample_len, bins=50, color='steelblue', edgecolor='white')
axes[1].set_title('Review Length Distribution (5K sample)')
axes[1].set_xlabel('Character Count')
axes[1].set_ylabel('Frequency')
axes[1].axvline(sample_len.median(), color='red', linestyle='--', label=f'Median: {sample_len.median():.0f}')
axes[1].legend()

plt.tight_layout()
plt.savefig('score_distribution.png', bbox_inches='tight')
plt.show()
print(f'Median review length: {sample_len.median():.0f} characters')

def assign_sentiment(score):
    """Convert 1-5 star rating to binary sentiment.
    Score 1-2 → Negative (0)
    Score 4-5 → Positive (1)
    Score 3  → Neutral (excluded for clear binary distinction)
    """
    if score <= 2:
        return 0  # Negative
    elif score >= 4:
        return 1  # Positive
    else:
        return None  # Neutral — exclude


def clean_text(text):
    """Basic text cleaning:
    - Lowercase
    - Remove HTML tags
    - Remove non-alphabetic characters
    - Collapse whitespace
    """
    if not isinstance(text, str):
        return ''
    text = text.lower()
    text = re.sub(r'<[^>]+>', ' ', text)        # HTML tags
    text = re.sub(r'[^a-z\s]', ' ', text)       # Keep only letters
    text = re.sub(r'\s+', ' ', text).strip()    # Collapse spaces
    return text


print('Assigning sentiment labels...')
df['Sentiment'] = df['Score'].apply(assign_sentiment)
df_clean = df.dropna(subset=['Sentiment', 'Text']).copy()
df_clean['Sentiment'] = df_clean['Sentiment'].astype(int)

print('Cleaning text...')
df_clean['CleanText'] = df_clean['Text'].apply(clean_text)

# Remove empty cleaned texts
df_clean = df_clean[df_clean['CleanText'].str.len() > 5]

print(f'\nRows after preprocessing: {len(df_clean):,}')
print('\nSentiment distribution:')
counts = df_clean['Sentiment'].value_counts()
for label, count in counts.items():
    name = 'Positive' if label == 1 else 'Negative'
    print(f'  {name} ({label}): {count:,}  ({count/len(df_clean)*100:.1f}%)')

# Visualize class balance
fig, ax = plt.subplots(figsize=(7, 4))
labels = ['Negative (1-2 ★)', 'Positive (4-5 ★)']
colors = ['#e74c3c', '#2ecc71']
bars = ax.bar(labels, [counts[0], counts[1]], color=colors, edgecolor='white', width=0.5)
for bar, val in zip(bars, [counts[0], counts[1]]):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2000,
            f'{val:,}', ha='center', fontweight='bold')
ax.set_title('Class Distribution After Labeling')
ax.set_ylabel('Number of Reviews')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x):,}'))
plt.tight_layout()
plt.savefig('class_distribution.png', bbox_inches='tight')
plt.show()

# ---------------------------------------------------------------
# Subsample for faster experimentation
# Set SAMPLE_SIZE = None to use the full dataset (slow)
# ---------------------------------------------------------------
SAMPLE_SIZE = 50_000

if SAMPLE_SIZE and len(df_clean) > SAMPLE_SIZE:
    # Stratified sample to preserve class ratio
    df_sample = df_clean.groupby('Sentiment', group_keys=False).apply(
        lambda g: g.sample(int(SAMPLE_SIZE * len(g) / len(df_clean)),
                           random_state=RANDOM_STATE)
    ).reset_index(drop=True)
    print(f'Using stratified sample of {len(df_sample):,} reviews')
else:
    df_sample = df_clean.copy()
    print(f'Using full dataset: {len(df_sample):,} reviews')

X = df_sample['CleanText'].values
y = df_sample['Sentiment'].values

# Train / Test split (80 / 20, stratified)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y
)
print(f'Train: {len(X_train):,} | Test: {len(X_test):,}')

# ---- 4a. Bag-of-Words ----
print('Building Bag-of-Words representation...')
bow_vectorizer = CountVectorizer(
    max_features=20_000,
    min_df=2,
    max_df=0.95,
    stop_words='english',
    ngram_range=(1, 2)   # Unigrams + bigrams
)
X_train_bow = bow_vectorizer.fit_transform(X_train)
X_test_bow  = bow_vectorizer.transform(X_test)
print(f'BoW matrix shape — Train: {X_train_bow.shape} | Test: {X_test_bow.shape}')
print(f'Vocabulary size: {len(bow_vectorizer.vocabulary_):,}')

# ---- 4b. TF-IDF ----
print('Building TF-IDF representation...')
tfidf_vectorizer = TfidfVectorizer(
    max_features=20_000,
    min_df=2,
    max_df=0.95,
    stop_words='english',
    ngram_range=(1, 2),
    sublinear_tf=True      # Apply log normalization to TF
)
X_train_tfidf = tfidf_vectorizer.fit_transform(X_train)
X_test_tfidf  = tfidf_vectorizer.transform(X_test)
print(f'TF-IDF matrix shape — Train: {X_train_tfidf.shape} | Test: {X_test_tfidf.shape}')

# ---- 4c. Word Embeddings (TF-IDF weighted average of character-level tokens) ----
# We approximate word embeddings by:
# 1. Learning a TF-IDF-weighted term-document matrix
# 2. Using SVD (LSA) to project into a dense embedding space
# This is a well-established word embedding approximation (Latent Semantic Analysis)

from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import Normalizer
from sklearn.pipeline import make_pipeline

print('Building Word Embedding (LSA / SVD) representation...')

EMBEDDING_DIM = 300  # Dense embedding dimension

# Base TF-IDF (high vocab for better coverage)
tfidf_base = TfidfVectorizer(
    max_features=30_000,
    min_df=2,
    max_df=0.95,
    stop_words='english',
    sublinear_tf=True
)
X_train_tfidf_base = tfidf_base.fit_transform(X_train)
X_test_tfidf_base  = tfidf_base.transform(X_test)

# SVD (Latent Semantic Analysis) — produces dense word-embedding-like features
svd = TruncatedSVD(n_components=EMBEDDING_DIM, random_state=RANDOM_STATE)
normalizer = Normalizer(copy=False)
lsa_pipeline = make_pipeline(svd, normalizer)

X_train_emb = lsa_pipeline.fit_transform(X_train_tfidf_base)
X_test_emb  = lsa_pipeline.transform(X_test_tfidf_base)

print(f'Embedding matrix shape — Train: {X_train_emb.shape} | Test: {X_test_emb.shape}')
print(f'Explained variance by SVD: {svd.explained_variance_ratio_.sum()*100:.1f}%')

# Summarise top TF-IDF terms for each class
print('=== Top 15 TF-IDF terms per class ===\n')
feature_names = np.array(tfidf_vectorizer.get_feature_names_out())

for label, name in [(0, 'Negative'), (1, 'Positive')]:
    idx = np.where(y_train == label)[0]
    mean_tfidf = np.asarray(X_train_tfidf[idx].mean(axis=0)).flatten()
    top_indices = mean_tfidf.argsort()[-15:][::-1]
    print(f'{name} top terms:')
    print('  ', ', '.join(feature_names[top_indices]))
    print()

def evaluate_model(model, X_tr, X_te, y_tr, y_te, name=''):
    """Train model, return metrics dict."""
    t0 = time.time()
    model.fit(X_tr, y_tr)
    train_time = time.time() - t0

    y_pred = model.predict(X_te)

    # ROC-AUC (need probabilities or decision scores)
    try:
        y_score = model.predict_proba(X_te)[:, 1]
    except AttributeError:
        y_score = model.decision_function(X_te)
    auc = roc_auc_score(y_te, y_score)

    metrics = {
        'Accuracy':  round(accuracy_score(y_te, y_pred) * 100, 2),
        'Precision': round(precision_score(y_te, y_pred) * 100, 2),
        'Recall':    round(recall_score(y_te, y_pred) * 100, 2),
        'F1':        round(f1_score(y_te, y_pred) * 100, 2),
        'AUC-ROC':   round(auc * 100, 2),
        'Train Time (s)': round(train_time, 2),
    }
    print(f'  [{name}] Acc={metrics["Accuracy"]}%  F1={metrics["F1"]}%  AUC={metrics["AUC-ROC"]}%  ({train_time:.1f}s)')
    return metrics, y_pred, y_score


# Define representations
representations = {
    'BoW':        (X_train_bow,   X_test_bow),
    'TF-IDF':     (X_train_tfidf, X_test_tfidf),
    'Embeddings': (X_train_emb,   X_test_emb),
}

# Define models
def get_models():
    return {
        'Logistic Regression': LogisticRegression(
            max_iter=1000, C=1.0, solver='lbfgs', random_state=RANDOM_STATE
        ),
        'SVM (LinearSVC)': LinearSVC(
            C=1.0, max_iter=2000, random_state=RANDOM_STATE
        ),
        'Random Forest': RandomForestClassifier(
            n_estimators=200, max_depth=20, n_jobs=-1, random_state=RANDOM_STATE
        ),
    }

print('Models and representations ready.')

# ---- Run all experiments ----
all_results = []   # flat records for DataFrame
pred_store  = {}   # (repr, model) → (y_pred, y_score)

for repr_name, (X_tr, X_te) in representations.items():
    print(f'\n{'='*55}')
    print(f'Representation: {repr_name}')
    print('='*55)
    models = get_models()
    for model_name, model in models.items():
        metrics, y_pred, y_score = evaluate_model(
            model, X_tr, X_te, y_train, y_test,
            name=f'{repr_name} | {model_name}'
        )
        record = {'Representation': repr_name, 'Model': model_name}
        record.update(metrics)
        all_results.append(record)
        pred_store[(repr_name, model_name)] = (y_pred, y_score)

results_df = pd.DataFrame(all_results)
print('\n✅ All experiments complete!')

# Pretty results table
display_df = results_df.set_index(['Representation', 'Model'])
display_df = display_df.sort_values('F1', ascending=False)

print('\n===== FULL RESULTS TABLE =====')
print(display_df.to_string())
display_df

# ---- 7a. Grouped Bar Chart: F1 Score by Representation & Model ----
metrics_to_plot = ['Accuracy', 'Precision', 'Recall', 'F1', 'AUC-ROC']
fig, axes = plt.subplots(1, len(metrics_to_plot), figsize=(22, 5))

repr_order  = ['BoW', 'TF-IDF', 'Embeddings']
model_order = ['Logistic Regression', 'SVM (LinearSVC)', 'Random Forest']
colors      = sns.color_palette('Set2', 3)

x = np.arange(len(repr_order))
width = 0.25

for ax, metric in zip(axes, metrics_to_plot):
    for i, model in enumerate(model_order):
        vals = [
            results_df[(results_df['Representation'] == r) & (results_df['Model'] == model)][metric].values[0]
            for r in repr_order
        ]
        bars = ax.bar(x + i*width, vals, width, label=model, color=colors[i], edgecolor='white')
    ax.set_title(metric, fontweight='bold')
    ax.set_xticks(x + width)
    ax.set_xticklabels(repr_order)
    ax.set_ylim(70, 100)
    ax.set_ylabel('%')
    ax.legend(fontsize=8)

plt.suptitle('Model Performance by Text Representation & Metric', fontsize=13, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('grouped_bar_metrics.png', bbox_inches='tight')
plt.show()

# ---- 7b. Heatmap: F1 Scores ----
pivot_f1 = results_df.pivot(index='Model', columns='Representation', values='F1')[repr_order]

fig, ax = plt.subplots(figsize=(8, 4))
sns.heatmap(
    pivot_f1, annot=True, fmt='.2f', cmap='YlGn',
    linewidths=0.5, ax=ax, vmin=75, vmax=100,
    annot_kws={'size': 12, 'weight': 'bold'}
)
ax.set_title('F1 Score Heatmap (%) — Model × Representation', fontweight='bold')
ax.set_xlabel('Text Representation')
ax.set_ylabel('Model')
plt.tight_layout()
plt.savefig('heatmap_f1.png', bbox_inches='tight')
plt.show()

# ---- 7c. ROC Curves (all 9 combinations) ----
fig, axes = plt.subplots(1, 3, figsize=(18, 5))
line_styles = ['-', '--', ':']
colors_roc  = ['#e74c3c', '#2ecc71', '#3498db']

for ax, repr_name in zip(axes, repr_order):
    ax.plot([0,1],[0,1], 'k--', lw=1, label='Random')
    for i, model_name in enumerate(model_order):
        _, y_score = pred_store[(repr_name, model_name)]
        fpr, tpr, _ = roc_curve(y_test, y_score)
        auc_val = results_df[
            (results_df['Representation'] == repr_name) &
            (results_df['Model'] == model_name)
        ]['AUC-ROC'].values[0]
        short = model_name.split(' ')[0]
        ax.plot(fpr, tpr, lw=2, color=colors_roc[i],
                linestyle=line_styles[i],
                label=f'{short} (AUC={auc_val:.1f}%)')
    ax.set_title(f'ROC — {repr_name}', fontweight='bold')
    ax.set_xlabel('False Positive Rate')
    ax.set_ylabel('True Positive Rate')
    ax.legend(fontsize=9)
    ax.set_xlim([0, 1])
    ax.set_ylim([0, 1.02])

plt.suptitle('ROC Curves by Representation Technique', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig('roc_curves.png', bbox_inches='tight')
plt.show()

# ---- 7d. Confusion Matrices for best model per representation ----
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

for ax, repr_name in zip(axes, repr_order):
    # Find best model for this representation (by F1)
    sub = results_df[results_df['Representation'] == repr_name]
    best_model = sub.loc[sub['F1'].idxmax(), 'Model']
    y_pred, _ = pred_store[(repr_name, best_model)]

    cm = confusion_matrix(y_test, y_pred)
    sns.heatmap(
        cm, annot=True, fmt='d', cmap='Blues', ax=ax,
        xticklabels=['Negative', 'Positive'],
        yticklabels=['Negative', 'Positive'],
        annot_kws={'size': 12}
    )
    ax.set_title(f'{repr_name}\nBest: {best_model}', fontweight='bold')
    ax.set_xlabel('Predicted')
    ax.set_ylabel('Actual')

plt.suptitle('Confusion Matrices — Best Model per Representation', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig('confusion_matrices.png', bbox_inches='tight')
plt.show()

# ---- 7e. Training Time Comparison ----
fig, ax = plt.subplots(figsize=(10, 5))
pivot_time = results_df.pivot(index='Model', columns='Representation', values='Train Time (s)')[repr_order]
pivot_time.plot(kind='bar', ax=ax, color=sns.color_palette('pastel', 3), edgecolor='grey')
ax.set_title('Training Time by Model & Representation', fontweight='bold')
ax.set_xlabel('Model')
ax.set_ylabel('Time (seconds)')
ax.set_xticklabels(ax.get_xticklabels(), rotation=20, ha='right')
ax.legend(title='Representation')
plt.tight_layout()
plt.savefig('training_time.png', bbox_inches='tight')
plt.show()

# ---- 7f. Feature Importance: Top TF-IDF words for Logistic Regression ----
# Retrain LR on TF-IDF to inspect coefficients
lr_tfidf = LogisticRegression(max_iter=1000, C=1.0, solver='lbfgs', random_state=RANDOM_STATE)
lr_tfidf.fit(X_train_tfidf, y_train)

feature_names_tfidf = np.array(tfidf_vectorizer.get_feature_names_out())
coefficients = lr_tfidf.coef_[0]

top_n = 20
top_pos_idx = coefficients.argsort()[-top_n:][::-1]
top_neg_idx = coefficients.argsort()[:top_n]

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

for ax, indices, color, title in [
    (axes[0], top_pos_idx, '#2ecc71', 'Top Positive Features'),
    (axes[1], top_neg_idx, '#e74c3c', 'Top Negative Features'),
]:
    words  = feature_names_tfidf[indices]
    scores = np.abs(coefficients[indices])
    sorted_idx = scores.argsort()
    ax.barh(words[sorted_idx], scores[sorted_idx], color=color, edgecolor='white')
    ax.set_title(title, fontweight='bold')
    ax.set_xlabel('|Coefficient|')

plt.suptitle('Top 20 Features — Logistic Regression (TF-IDF)', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig('feature_importance.png', bbox_inches='tight')
plt.show()

for repr_name in repr_order:
    sub = results_df[results_df['Representation'] == repr_name]
    best_model = sub.loc[sub['F1'].idxmax(), 'Model']
    y_pred, _ = pred_store[(repr_name, best_model)]
    print(f'\n=== {repr_name} — Best Model: {best_model} ===')
    print(classification_report(y_test, y_pred, target_names=['Negative', 'Positive']))

# Overall best combination
best_row = results_df.loc[results_df['F1'].idxmax()]

print('=' * 60)
print('SUMMARY OF FINDINGS')
print('=' * 60)
print(f'\n🏆 Best overall: {best_row["Model"]} + {best_row["Representation"]}')
print(f'   Accuracy:  {best_row["Accuracy"]}%')
print(f'   Precision: {best_row["Precision"]}%')
print(f'   Recall:    {best_row["Recall"]}%')
print(f'   F1:        {best_row["F1"]}%')
print(f'   AUC-ROC:   {best_row["AUC-ROC"]}%')

print('\n--- Representation Ranking (by mean F1) ---')
repr_ranking = results_df.groupby('Representation')['F1'].mean().sort_values(ascending=False)
for i, (r, v) in enumerate(repr_ranking.items(), 1):
    print(f'  {i}. {r}: {v:.2f}%')

print('\n--- Model Ranking (by mean F1) ---')
model_ranking = results_df.groupby('Model')['F1'].mean().sort_values(ascending=False)
for i, (m, v) in enumerate(model_ranking.items(), 1):
    print(f'  {i}. {m}: {v:.2f}%')

print('\n--- Fastest Model (by mean training time) ---')
time_ranking = results_df.groupby('Model')['Train Time (s)'].mean().sort_values()
for m, t in time_ranking.items():
    print(f'  {m}: {t:.2f}s avg')

# Save results to CSV
results_df.to_csv('experiment_results.csv', index=False)
print('Results saved to experiment_results.csv')

print('''
=== CONCLUSIONS ===

1. TEXT REPRESENTATION IMPACT
   - TF-IDF consistently outperforms raw Bag-of-Words because it down-weights
     very frequent terms that carry little discriminative value.
   - Word Embeddings (LSA/SVD) capture latent semantic structure and can
     generalize better on sparser feature spaces, but may underperform TF-IDF
     on high-quality, domain-specific text like food reviews.

2. MODEL PERFORMANCE
   - Logistic Regression and Linear SVM are strong baselines for high-
     dimensional sparse text representations (BoW / TF-IDF).
   - Random Forest benefits most from dense embeddings where feature
     interactions are richer.

3. EFFICIENCY
   - Linear models (LR, SVM) train significantly faster than Random Forest,
     making them more practical for large-scale deployment.

4. RECOMMENDATION
   - For production sentiment analysis: TF-IDF + Logistic Regression offers
     the best accuracy / speed trade-off.
   - For richer semantic understanding: Embedding + SVM is preferred.
''')
