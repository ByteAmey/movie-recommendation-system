# Importing Dependencies
import difflib
import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load data (path is relative to this file)
BASE_DIR = Path(__file__).resolve().parent.parent
df = pd.read_csv(BASE_DIR / "data" / "movies.csv")

# Combine the selected features
features = ['genres', 'keywords', 'tagline', 'cast', 'director']
combined = df[features].fillna('').agg(' '.join, axis=1)

# Vectorize and compute similarity
vectors = TfidfVectorizer().fit_transform(combined)
similarity = cosine_similarity(vectors)

titles = df['title'].tolist()

# Making Function for movie recommendation
def recommend(movie_name, n=10):
    matches = difflib.get_close_matches(movie_name, titles)
    if not matches:
        return None, []

    match = matches[0]
    index = titles.index(match)
    ranked = sorted(enumerate(similarity[index]), key=lambda x: x[1], reverse=True)
    suggestions = [titles[i] for i, _ in ranked if i != index][:n]
    return match, suggestions

# Running the movie recommendation Function
if __name__ == "__main__":
    match, suggestions = recommend(input("Enter movie name: "))

    if match is None:
        print("Movie not found. Please check the spelling.")
    else:
        print(f"Movies similar to {match}:")
        for number, title in enumerate(suggestions, start=1):
            print(f"{number}. {title}")