"""Content-based movie recommender built on the TMDB 5000 dataset.

Each movie is turned into a "tags" string (overview + genres + keywords +
top 3 cast + director). Tags are stemmed, vectorised with a bag-of-words
model, and movies are compared with cosine similarity.
"""

import ast
from pathlib import Path

import pandas as pd
from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA_DIR = Path(__file__).parent / "data"

_stemmer = PorterStemmer()


def _names(obj):
    """Turn a JSON-like string list of dicts into a list of 'name' values."""
    return [item["name"] for item in ast.literal_eval(obj)]


def _top_cast(obj, n=3):
    return _names(obj)[:n]


def _director(obj):
    for item in ast.literal_eval(obj):
        if item["job"] == "Director":
            return [item["name"]]
    return []


def _no_spaces(words):
    # "Sam Worthington" -> "SamWorthington" so a full name stays one token
    return [w.replace(" ", "") for w in words]


def _stem(text):
    return " ".join(_stemmer.stem(word) for word in text.split())


def load_movies(data_dir=DATA_DIR):
    """Load and clean the TMDB CSVs into a DataFrame with title, genres and tags."""
    movies = pd.read_csv(data_dir / "tmdb_5000_movies.csv")
    credits = pd.read_csv(data_dir / "tmdb_5000_credits.csv")

    # Join on the TMDB id: titles are not unique (e.g. two "Batman" movies)
    movies = movies.merge(credits.drop(columns="title"), left_on="id", right_on="movie_id")
    movies = movies[["movie_id", "title", "overview", "genres", "keywords", "cast", "crew"]]
    movies = movies.dropna().reset_index(drop=True)

    movies["genres"] = movies["genres"].apply(_names)
    movies["keywords"] = movies["keywords"].apply(_names)
    movies["cast"] = movies["cast"].apply(_top_cast)
    movies["crew"] = movies["crew"].apply(_director)
    movies["overview"] = movies["overview"].apply(str.split)

    tags = (
        movies["overview"]
        + movies["genres"].apply(_no_spaces)
        + movies["keywords"].apply(_no_spaces)
        + movies["cast"].apply(_no_spaces)
        + movies["crew"].apply(_no_spaces)
    )

    df = movies[["movie_id", "title"]].copy()
    df["genres"] = movies["genres"].apply(", ".join)
    df["tags"] = tags.apply(lambda words: _stem(" ".join(words).lower()))
    return df


def build_similarity(df):
    """Return the movie-by-movie cosine similarity matrix."""
    vectorizer = CountVectorizer(max_features=5000, stop_words="english")
    vectors = vectorizer.fit_transform(df["tags"])
    return cosine_similarity(vectors)


def recommend(title, df, similarity, n=5):
    """Return the n movies most similar to `title` as a DataFrame."""
    matches = df.index[df["title"] == title]
    if len(matches) == 0:
        raise ValueError(f"Movie not found: {title!r}")
    distances = list(enumerate(similarity[matches[0]]))
    distances.sort(key=lambda pair: pair[1], reverse=True)
    top = [i for i, _ in distances if i != matches[0]][:n]
    return df.iloc[top][["movie_id", "title", "genres"]].reset_index(drop=True)


if __name__ == "__main__":
    # Quick check from the terminal:  python recommender.py
    movies_df = load_movies()
    sim = build_similarity(movies_df)
    for movie in ["Avatar", "Batman Begins"]:
        print(f"\nBecause you liked {movie}:")
        for t in recommend(movie, movies_df, sim)["title"]:
            print("  -", t)
