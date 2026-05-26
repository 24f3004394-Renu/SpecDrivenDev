from flask import Flask, render_template, request, jsonify
import json
import os
import random
from datetime import datetime

app = Flask(__name__)
DATA_FILE = "movies.json"


def load_movies():
    """Load movies from JSON file."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    return []


def save_movies(movies):
    """Save movies to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(movies, f, indent=2)


@app.route("/")
def index():
    """Render the main page."""
    return render_template("index.html")


@app.route("/api/movies", methods=["GET"])
def get_movies():
    """Get all movies."""
    movies = load_movies()
    return jsonify(movies)


@app.route("/api/movies/<int:movie_id>", methods=["GET"])
def get_movie(movie_id):
    """Get a single movie by ID."""
    movies = load_movies()
    
    for movie in movies:
        if int(movie.get("id", 0)) == movie_id:
            return jsonify(movie)
    
    return jsonify({"error": "Movie not found"}), 404


@app.route("/api/movies", methods=["POST"])
def add_movie():
    """Add a new movie."""
    data = request.json
    movies = load_movies()
    
    # Check if movie already exists
    if any(m["title"].lower() == data["title"].lower() for m in movies):
        return jsonify({"error": "Movie already exists"}), 400
    
    movie = {
        "id": max([int(m.get("id", 0)) for m in movies], default=0) + 1,
        "title": data["title"],
        "year": data.get("year", "Unknown"),
        "watched": False,
        "rating": 0,
        "date_added": datetime.now().strftime("%Y-%m-%d")
    }
    
    movies.append(movie)
    save_movies(movies)
    return jsonify(movie), 201


@app.route("/api/movies/<int:movie_id>", methods=["PUT"])
def update_movie(movie_id):
    """Update a movie (toggle watched, update rating, etc.)."""
    data = request.json
    movies = load_movies()
    
    for movie in movies:
        if int(movie.get("id", 0)) == movie_id:
            if "watched" in data:
                movie["watched"] = data["watched"]
            if "rating" in data:
                movie["rating"] = data["rating"]
            save_movies(movies)
            return jsonify(movie)
    
    return jsonify({"error": "Movie not found"}), 404


@app.route("/api/movies/<int:movie_id>", methods=["DELETE"])
def delete_movie(movie_id):
    """Delete a movie."""
    movies = load_movies()
    
    for i, movie in enumerate(movies):
        if int(movie.get("id", 0)) == movie_id:
            deleted = movies.pop(i)
            save_movies(movies)
            return jsonify(deleted)
    
    return jsonify({"error": "Movie not found"}), 404


@app.route("/api/stats", methods=["GET"])
def get_stats():
    """Get movie statistics."""
    movies = load_movies()
    
    if not movies:
        return jsonify({
            "total": 0,
            "watched": 0,
            "unwatched": 0,
            "avg_rating": 0
        })
    
    watched = sum(1 for m in movies if m["watched"])
    unwatched = len(movies) - watched
    rated_movies = [m for m in movies if m.get("rating", 0) > 0]
    avg_rating = sum(m["rating"] for m in rated_movies) / len(rated_movies) if rated_movies else 0
    
    return jsonify({
        "total": len(movies),
        "watched": watched,
        "unwatched": unwatched,
        "avg_rating": round(avg_rating, 1)
    })


@app.route("/api/recommend", methods=["GET"])
def get_recommendation():
    """Get a random movie recommendation."""
    movies = load_movies()
    
    if not movies:
        return jsonify({"error": "No movies in your list"}), 404
    
    # First, try to find an unwatched movie
    unwatched = [m for m in movies if not m["watched"]]
    if unwatched:
        return jsonify(random.choice(unwatched))
    
    # If all movies are watched, return a random movie from the list
    return jsonify(random.choice(movies))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
