<div align="center">

# 🎬 Movie Recommender System

**Pick a movie you like and get 5 similar ones, based on story, genres, keywords, cast and director.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

<img src="assets/app-screenshot.png" alt="The app showing five recommendations for Batman Begins" width="750">

</div>

## ✨ Features

- 🎯 Recommends 5 similar movies from a catalogue of 4,800
- 🧠 Content-based: needs no user ratings or watch history
- 🔗 Links every result to its TMDB page
- ⚡ Builds the model once, then reuses it for every recommendation

## 🧠 How it works

```mermaid
flowchart LR
    A[TMDB 5000 dataset] --> B[Combine text into tags]
    B --> C[Stem words]
    C --> D[Bag-of-words vectors]
    D --> E[Cosine similarity]
    E --> F[Top 5 movies]
```

1. **Combine:** each movie's overview, genres, keywords, top 3 actors and director become one *tags* text.
2. **Stem:** NLTK's Porter Stemmer reduces words to their root, so *love*, *loved* and *loving* count as one.
3. **Vectorise:** `CountVectorizer` turns the tags into vectors using the 5,000 most common words, without English stop words.
4. **Compare:** cosine similarity finds the movies closest to the one you picked.

## 🚀 Run it locally

You need Python 3.10 or newer.

```bash
git clone https://github.com/YOUR-USERNAME/movie-recommender-system.git
cd movie-recommender-system
python -m venv venv
venv\Scripts\activate        # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens at http://localhost:8501. The first load takes a little while because the model is being built.

For a quick check in the terminal, without the web app, run `python recommender.py`.

## 📁 Project structure

```
movie-recommender-system/
├── app.py                 # Streamlit web app
├── recommender.py         # Data cleaning, model and recommend()
├── notebooks/
│   └── movie_recommender_system.ipynb   # Step-by-step exploration
├── data/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
├── assets/
│   └── app-screenshot.png
└── requirements.txt
```

## 🔮 Possible improvements

- [ ] Show movie posters using the TMDB API
- [ ] Try TF-IDF or sentence embeddings instead of bag-of-words
- [ ] Deploy on Streamlit Community Cloud

## 🙏 Data

[TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) on Kaggle.
