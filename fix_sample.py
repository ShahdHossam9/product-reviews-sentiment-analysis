import json

with open("sentiment_analysis.ipynb", "r", encoding="utf-8") as f:
    nb = json.load(f)

for cell in nb.get("cells", []):
    if cell.get("cell_type") == "code":
        source = cell.get("source", [])
        new_source = []
        skip = False
        for line in source:
            if "df_sample = df_clean.groupby('Sentiment'" in line:
                new_source.append("    df_sample, _ = train_test_split(df_clean, train_size=SAMPLE_SIZE, stratify=df_clean['Sentiment'], random_state=RANDOM_STATE)\n")
                skip = True
            elif skip:
                if ").reset_index(drop=True)" in line:
                    skip = False
            else:
                new_source.append(line)
        cell["source"] = new_source

with open("sentiment_analysis.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb, f, indent=1)
