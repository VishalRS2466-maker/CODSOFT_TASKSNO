"""
CodSoft AI Internship - Task 4
Simple Content-Based Movie Recommendation System
Run: python main.py
"""

MOVIES = [
    {"title": "Inception", "genres": {"sci-fi", "thriller", "action"}},
    {"title": "Interstellar", "genres": {"sci-fi", "drama", "adventure"}},
    {"title": "The Dark Knight", "genres": {"action", "crime", "drama"}},
    {"title": "Toy Story", "genres": {"animation", "comedy", "family"}},
    {"title": "Finding Nemo", "genres": {"animation", "adventure", "family"}},
    {"title": "The Hangover", "genres": {"comedy"}},
    {"title": "Avengers: Endgame", "genres": {"action", "sci-fi", "adventure"}},
    {"title": "The Notebook", "genres": {"romance", "drama"}},
    {"title": "Coco", "genres": {"animation", "family", "drama"}},
    {"title": "John Wick", "genres": {"action", "thriller"}}
]


def recommend(preferred_genres, watched_title=None, limit=5):
    """Rank movies by the number of genres matching the user's preferences."""
    watched = watched_title.lower().strip() if watched_title else ""
    scored = []

    for movie in MOVIES:
        if movie["title"].lower() == watched:
            continue

        score = len(movie["genres"] & preferred_genres)
        if score > 0:
            scored.append((score, movie["title"], sorted(movie["genres"])))

    scored.sort(key=lambda item: (-item[0], item[1]))
    return scored[:limit]


def main():
    print("=" * 52)
    print("          MOVIE RECOMMENDATION SYSTEM")
    print("=" * 52)
    print("Available genres: action, sci-fi, thriller, drama, comedy,")
    print("animation, family, adventure, crime, romance")

    raw = input("\nEnter your preferred genres separated by commas: ")
    preferences = {genre.strip().lower() for genre in raw.split(",") if genre.strip()}
    preferences = {"sci-fi" if g in {"scifi", "sci fi"} else g for g in preferences}

    if not preferences:
        print("Please enter at least one genre.")
        return

    watched = input("Enter a movie you have already watched (or press Enter): ")
    results = recommend(preferences, watched)

    print("\nRecommended movies:")
    if not results:
        print("No matching movies found. Try different genres.")
    else:
        for number, (score, title, genres) in enumerate(results, start=1):
            print(f"{number}. {title} | Matching genres: {score} | Genres: {', '.join(genres)}")


if __name__ == "__main__":
    main()
