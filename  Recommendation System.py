# Task 4: Simple Recommendation System

movies = {
    "action": ["Avengers", "John Wick", "Batman"],
    "comedy": ["3 Idiots", "Hera Pheri", "Dhamaal"],
    "horror": ["The Conjuring", "Annabelle", "Insidious"],
    "romance": ["Titanic", "Jab We Met", "Veer-Zaara"]
}

print("Movie Recommendation System")
print("Genres: action, comedy, horror, romance")

genre = input("Enter your favourite genre: ").lower()

if genre in movies:
    print("\nRecommended Movies:")
    for movie in movies[genre]:
        print("-", movie)
else:
    print("Sorry, genre not available.")