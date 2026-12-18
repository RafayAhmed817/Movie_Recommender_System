"""Streamlit web app for the movie recommender.

Run with:  streamlit run app.py
"""

import streamlit as st

from recommender import build_similarity, load_movies, recommend

st.set_page_config(page_title="Movie Recommender", page_icon="🎬")


@st.cache_resource(show_spinner="Building the recommendation model...")
def get_model():
    df = load_movies()
    return df, build_similarity(df)


movies, similarity = get_model()

st.title("🎬 Movie Recommender System")
st.write(
    "Pick a movie you like and get 5 similar movies, based on its story, "
    "genres, keywords, top cast and director."
)

titles = sorted(movies["title"].unique())
selected = st.selectbox("Choose a movie", titles, index=titles.index("Avatar"))

if st.button("Recommend", type="primary"):
    results = recommend(selected, movies, similarity, n=5)
    st.subheader(f"Because you liked {selected}:")
    for i, row in results.iterrows():
        tmdb_url = f"https://www.themoviedb.org/movie/{row['movie_id']}"
        st.markdown(f"**{i + 1}. [{row['title']}]({tmdb_url})**  \n_{row['genres']}_")
