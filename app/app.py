import streamlit as st
import pickle
import requests
import os

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="Movie Recommender System", layout="wide")

# -----------------------------
# CUSTOM DARK THEME STYLE
# -----------------------------
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
    color: white;
}

h1 {
    text-align: center;
    color: white;
}

label {
    color: white !important;
}

.stButton>button {
    background-color: #E50914;
    color: white;
    border-radius: 8px;
    padding: 10px 20px;
    font-weight: bold;
}

.stButton>button:hover {
    background-color: #b20710;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# LOAD DATA
# -----------------------------
movies = pickle.load(open("models/movies_list.pkl", 'rb'))
similarity = pickle.load(open("models/similarity.pkl", 'rb'))

movies_list = movies['title'].values

# -----------------------------
# FETCH POSTER FUNCTION
# -----------------------------
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=c7ec19ffdd3279641fb606d19ceb9bb1&language=en-US"
    data = requests.get(url).json()
    poster_path = data.get('poster_path')
    if poster_path:
        return "https://image.tmdb.org/t/p/w500/" + poster_path
    return None

# -----------------------------
# RECOMMEND FUNCTION
# -----------------------------
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    
    recommended_movies = []
    recommended_posters = []

    for i in distances[1:6]:
        movie_id = movies.iloc[i[0]].id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_posters

# -----------------------------
# UI
# -----------------------------
st.title("Movie Recommender System")

selected_movie = st.selectbox("Select movie from dropdown", movies_list)

if st.button("Show Recommend"):
    names, posters = recommend(selected_movie)
    
    cols = st.columns(5)

    for col, name, poster in zip(cols, names, posters):
        with col:
            st.markdown(f"**{name}**")
            if poster:
                st.image(poster)