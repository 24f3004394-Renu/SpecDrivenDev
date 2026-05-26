import json
import os
from datetime import datetime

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


def add_movie(movies):
    """Add a new movie."""
    title = input("Enter movie title: ").strip()
    
    if any(m["title"].lower() == title.lower() for m in movies):
        print("❌ Movie already exists!\n")
        return
    
    year = input("Enter release year (optional): ").strip()
    
    movie = {
        "title": title,
        "year": year if year else "Unknown",
        "watched": False,
        "rating": 0,
        "date_added": datetime.now().strftime("%Y-%m-%d")
    }
    
    movies.append(movie)
    save_movies(movies)
    print(f"✅ '{title}' added to your list!\n")


def view_movies(movies):
    """Display all movies."""
    if not movies:
        print("📽️  No movies in your list yet!\n")
        return
    
    print("\n" + "="*70)
    print(f"{'Title':<30} {'Year':<8} {'Status':<12} {'Rating':<8}")
    print("="*70)
    
    for i, movie in enumerate(movies, 1):
        status = "✓ Watched" if movie["watched"] else "✗ Not watched"
        rating = f"{movie['rating']}/10" if movie['rating'] > 0 else "-"
        print(f"{movie['title']:<30} {movie['year']:<8} {status:<12} {rating:<8}")
    
    print("="*70 + "\n")


def mark_watched(movies):
    """Mark a movie as watched/unwatched."""
    view_movies(movies)
    
    try:
        idx = int(input("Enter movie number to toggle watched status (or 0 to cancel): ")) - 1
        if idx == -1:
            return
        if 0 <= idx < len(movies):
            movies[idx]["watched"] = not movies[idx]["watched"]
            status = "marked as watched" if movies[idx]["watched"] else "marked as unwatched"
            print(f"✅ '{movies[idx]['title']}' {status}!\n")
            save_movies(movies)
        else:
            print("❌ Invalid movie number!\n")
    except ValueError:
        print("❌ Please enter a valid number!\n")


def rate_movie(movies):
    """Rate a movie."""
    view_movies(movies)
    
    try:
        idx = int(input("Enter movie number to rate (or 0 to cancel): ")) - 1
        if idx == -1:
            return
        if 0 <= idx < len(movies):
            rating = float(input("Enter rating (0-10): "))
            if 0 <= rating <= 10:
                movies[idx]["rating"] = rating
                print(f"✅ '{movies[idx]['title']}' rated {rating}/10!\n")
                save_movies(movies)
            else:
                print("❌ Rating must be between 0 and 10!\n")
        else:
            print("❌ Invalid movie number!\n")
    except ValueError:
        print("❌ Please enter a valid number!\n")


def remove_movie(movies):
    """Remove a movie from the list."""
    view_movies(movies)
    
    try:
        idx = int(input("Enter movie number to remove (or 0 to cancel): ")) - 1
        if idx == -1:
            return
        if 0 <= idx < len(movies):
            title = movies[idx]["title"]
            confirm = input(f"Are you sure you want to delete '{title}'? (y/n): ").lower()
            if confirm == 'y':
                movies.pop(idx)
                print(f"✅ '{title}' removed!\n")
                save_movies(movies)
            else:
                print("❌ Deletion cancelled!\n")
        else:
            print("❌ Invalid movie number!\n")
    except ValueError:
        print("❌ Please enter a valid number!\n")


def show_stats(movies):
    """Display movie statistics."""
    if not movies:
        print("📽️  No movies in your list yet!\n")
        return
    
    watched = sum(1 for m in movies if m["watched"])
    unwatched = len(movies) - watched
    avg_rating = sum(m["rating"] for m in movies if m["rating"] > 0) / len([m for m in movies if m["rating"] > 0]) if any(m["rating"] > 0 for m in movies) else 0
    
    print("\n" + "="*50)
    print("📊 MOVIE TRACKER STATISTICS")
    print("="*50)
    print(f"Total movies: {len(movies)}")
    print(f"Watched: {watched}")
    print(f"Not watched: {unwatched}")
    print(f"Average rating: {avg_rating:.1f}/10" if avg_rating > 0 else "No ratings yet")
    print("="*50 + "\n")


def show_menu():
    """Display main menu."""
    print("\n" + "="*50)
    print("🎬 MOVIE TRACKER")
    print("="*50)
    print("1. View all movies")
    print("2. Add a movie")
    print("3. Mark as watched/unwatched")
    print("4. Rate a movie")
    print("5. Remove a movie")
    print("6. Show statistics")
    print("7. Exit")
    print("="*50)


def main():
    """Main application loop."""
    print("\n🎬 Welcome to Movie Tracker!")
    
    while True:
        show_menu()
        movies = load_movies()
        
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == "1":
            view_movies(movies)
        elif choice == "2":
            add_movie(movies)
        elif choice == "3":
            mark_watched(movies)
        elif choice == "4":
            rate_movie(movies)
        elif choice == "5":
            remove_movie(movies)
        elif choice == "6":
            show_stats(movies)
        elif choice == "7":
            print("\n👋 Thanks for using Movie Tracker! Goodbye!\n")
            break
        else:
            print("❌ Invalid choice! Please try again.\n")


if __name__ == "__main__":
    main()
