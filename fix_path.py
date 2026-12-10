import json

with open("sentiment_analysis.ipynb", "r", encoding="utf-8") as f:
    nb = json.load(f)

for cell in nb.get("cells", []):
    if cell.get("cell_type") == "code":
        source = cell.get("source", [])
        for i, line in enumerate(source):
            if "'/mnt/user-data/uploads/Reviews.csv'" in line:
                source[i] = line.replace("'/mnt/user-data/uploads/Reviews.csv'", "'Reviews.csv'")

with open("sentiment_analysis.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb, f, indent=1)
