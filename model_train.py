import ast
import pickle
import re
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

print("🚀 Loading TMDB datasets...")
movies = pd.read_csv("tmdb_5000_movies.csv")
credits = pd.read_csv("tmdb_5000_credits.csv")

# 1. Merge datasets on title
movies = movies.merge(credits, on="title")

# 2. Normalize ID column name
if "movie_id" not in movies.columns:
    if "id" in movies.columns:
        movies.rename(columns={"id": "movie_id"}, inplace=True)
    elif "movie_id_x" in movies.columns:
        movies.rename(columns={"movie_id_x": "movie_id"}, inplace=True)
    elif "movie_id_y" in movies.columns:
        movies.rename(columns={"movie_id_y": "movie_id"}, inplace=True)

# 3. Select relevant columns
movies = movies[[
    "movie_id",
    "title",
    "overview",
    "genres",
    "keywords",
    "cast",
    "crew",
]]
movies.dropna(inplace=True)

# 4. Parsing helpers
def convert(text):
    return [item["name"] for item in ast.literal_eval(str(text))]

def convert_cast(text):
    return [item["name"] for item in ast.literal_eval(str(text))[:3]]

def fetch_director(text):
    for item in ast.literal_eval(str(text)):
        if item.get("job") == "Director":
            return [item["name"]]
    return []

print("🧹 Preprocessing & feature engineering...")
movies["genres"] = movies["genres"].apply(convert)
movies["keywords"] = movies["keywords"].apply(convert)
movies["cast"] = movies["cast"].apply(convert_cast)
movies["crew"] = movies["crew"].apply(fetch_director)
movies["overview"] = movies["overview"].apply(
    lambda x: x.split() if isinstance(x, str) else []
)

# 5. Remove spaces in entities
for col in ["genres", "keywords", "cast", "crew"]:
    movies[col] = movies[col].apply(lambda x: [i.replace(" ", "") for i in x])

# 6. Combine tags
movies["tags"] = (
    movies["overview"]
    + movies["genres"]
    + movies["keywords"]
    + movies["cast"]
    + movies["crew"]
)

new_df = movies[["movie_id", "title", "tags"]].copy()
new_df["tags"] = new_df["tags"].apply(lambda x: " ".join(x).lower())

# 7. Basic Suffix Trimming (NLTK Replacement)
def simple_stem(text):
    return " ".join([re.sub(r'(ing|ed|es|s)$', '', word) for word in text.split()])

new_df["tags"] = new_df["tags"].apply(simple_stem)

# 8. Text Vectorization & Cosine Similarity
print("⚡ Computing vector representations and cosine similarity...")
cv = CountVectorizer(max_features=5000, stop_words="english")
vectors = cv.fit_transform(new_df["tags"]).toarray()

similarity = cosine_similarity(vectors)

# 9. Export Model Files
print("💾 Saving pickle files...")
pickle.dump(new_df.to_dict(), open("movie_dict.pkl", "wb"))
pickle.dump(similarity, open("similarity.pkl", "wb"))

print("✅ Model trained & files exported successfully!")