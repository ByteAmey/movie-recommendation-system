<div align="center">

# 🎬 Movie Recommendation System

**Type a movie you like. Get 10 similar ones.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

</div>

<!-- Add a screenshot: save it as screenshot.png in the repo root, then remove these comment markers
![App screenshot](screenshot.png)
-->

## ✨ Features

- 🎯 **Content-based recommendations** from a dataset of 4,803 movies
- 🔤 **Typo-tolerant search** that finds the closest matching title
- ⚡ **FastAPI backend** with a simple JSON endpoint
- 🌙 **Clean dark interface** built with plain HTML, CSS and JavaScript

## 🧠 How It Works

```mermaid
flowchart LR
    A[Movie name] --> B[Fuzzy title match]
    B --> C[Look up similarity scores]
    C --> D[Top 10 similar movies]
```

1. Each movie's **genres, keywords, tagline, cast and director** are combined into one text.
2. **TF-IDF** turns that text into numbers, giving rarer words more weight.
3. **Cosine similarity** measures how close each pair of movies is.
4. Your input is matched to a title with `difflib`, and the 10 closest movies are returned.

## 📁 Project Structure

```
├── backend/
│   └── server.py        # FastAPI app
├── training/
│   └── model.py         # Recommendation logic
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── data/
│   └── movies.csv
├── requirements.txt
└── README.md
```

## 🚀 Getting Started

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/anime-movie-recommendation-system.git
cd anime-movie-recommendation-system

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the server
uvicorn backend.server:app --reload
```

Then open **http://127.0.0.1:8000** in your browser.

Prefer the terminal? Run `python training/model.py`.

## 🔌 API

```
GET /recommend?movie=avatar
```

The response looks like this (list shortened):

```json
{
  "match": "Avatar",
  "suggestions": ["Alien", "Aliens", "Guardians of the Galaxy", "..."]
}
```

If no close title is found, the API returns `404`.

## 🔮 Future Improvements

- [ ] Case-insensitive search
- [ ] Movie posters and ratings in the results
- [ ] Title suggestions while typing
- [ ] Live deployment

## 🤝 Contributing

Suggestions and pull requests are welcome. If you like this project, give it a ⭐
