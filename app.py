import pickle
import pandas as pd
import requests
import streamlit as st

# Replace with your free OMDb API key or the public demo key
OMDB_API_KEY = "trilogy"  # or get your own free key at omdbapi.com


def fetch_poster(movie_title):
  """Fetches high-quality poster from OMDb by movie title."""
  clean_title = requests.utils.quote(movie_title)
  url = f"https://www.omdbapi.com/?t={clean_title}&apikey={OMDB_API_KEY}"
  try:
    response = requests.get(url, timeout=5)
    data = response.json()
    poster = data.get("Poster")
    if poster and poster != "N/A":
      return poster
  except Exception:
    pass
  return f"https://placehold.co/500x750/1e293b/ffffff.png?text={clean_title}"


def recommend(movie):
  movie_index = movies[movies["title"] == movie].index[0]
  distances = similarity[movie_index]
  movies_list = sorted(
      list(enumerate(distances)), reverse=True, key=lambda x: x[1]
  )[1:6]

  recommended_movies = []
  recommended_movie_posters = []

  for i in movies_list:
    title = movies.iloc[i[0]].title
    recommended_movies.append(title)
    recommended_movie_posters.append(fetch_poster(title))

  return recommended_movies, recommended_movie_posters


st.set_page_config(page_title="Movie Recommender", layout="wide")
st.title("🎬 Movie Recommender System")

movies_dict = pickle.load(open("movie_dict.pkl", "rb"))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open("similarity.pkl", "rb"))

selected_movie_name = st.selectbox(
    "Search or select a movie to get recommendations:", movies["title"].values
)

if st.button("Recommend 🍿"):
  names, posters = recommend(selected_movie_name)
  cols = st.columns(5)
  for idx, col in enumerate(cols):
    with col:
      st.text(names[idx])
      st.image(posters[idx], use_container_width=True)