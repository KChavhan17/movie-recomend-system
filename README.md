# 🎬 Movie Recommender System

A Content-Based Movie Recommender web application built with Python, Scikit-Learn, and Streamlit using the TMDB 5000 Movie Dataset.

---

## 📌 Project Overview
This machine learning project suggests similar movies based on:
- **Genre & Keywords**
- **Plot Overview**
- **Top 3 Lead Cast Members**
- **Director**

Textual metadata is processed using Natural Language Processing (NLP) techniques (Porter Stemming, Bag-of-Words Vectorization via `CountVectorizer`) and ranked using **Cosine Similarity**.

---

## 🚀 Features
- 🔍 **Interactive Selection**: Search or pick any movie from a 4,800+ title catalog.
- 🎯 **Top 5 Recommendations**: Instant content-based similarity calculation.
- 🖼️ **Live Poster Retrieval**: Real-time high-resolution movie poster display via API.
- ⚡ **Optimized Data Pipeline**: Lightweight, preprocessed dataset for fast execution.

---

## 📁 Project Structure
\`\`\`text
movie-recomend-system/
│
├── tmdb_5000_movies.csv     # Movie metadata (genres, keywords, overview)
├── tmdb_5000_credits.csv    # Cast and crew information
├── model_train.py           # NLP pipeline & similarity matrix generator
├── app.py                   # Streamlit web application
├── movie_dict.pkl           # Processed movie dictionary artifact
├── similarity.pkl           # Cosine similarity matrix (Tracked via Git LFS)
├── requirements.txt         # Project dependencies
├── .gitattributes           # Git LFS configuration
└── README.md                # Project documentation
\`\`\`

---

## 🛠️ Installation & Setup

### 1. Clone the Repository
\`\`\`bash
git clone https://github.com/mrrihan-604/movie-recomend-system.git
cd movie-recomend-system
\`\`\`

### 2. Install Dependencies
\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 3. Generate Model Artifacts (Optional if .pkl exists)
\`\`\`bash
python model_train.py
\`\`\`

### 4. Run the Web Application
\`\`\`bash
streamlit run app.py
\`\`\`

---

## 📦 Git Large File Storage (LFS)
Because `similarity.pkl` exceeds standard GitHub upload limits, this project uses **Git LFS**:
\`\`\`bash
git lfs install
git lfs pull
\`\`\`