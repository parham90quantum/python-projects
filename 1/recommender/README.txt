================================================================================
MINI RECOMMENDER SYSTEM
================================================================================

A simple movie recommendation system that finds similar users based on
their favorite movies and suggests new movies to watch.

================================================================================
TECHNOLOGIES
================================================================================

- Python 3.x
- JSON (for data storage)

================================================================================
HOW IT WORKS
================================================================================

1. User enters their name
2. If user exists, load their favorite movies
3. If user is new, ask for 3 favorite movies
4. Find the most similar user (most movie matches)
5. Recommend a movie from that user that you haven't watched

================================================================================
DATA STORAGE
================================================================================

User data is stored in 'users.json' file:
{
    "Ali": ["Inception", "Matrix"],
    "Sara": ["Titanic", "Inception"],
    "Par": ["Matrix", "Inception", "Interstellar"]
}

================================================================================
SAMPLE OUTPUT
================================================================================

Hello and welcome to the Mini (Recommendation System).
Enter your name: Parham
The user is similar to Par and you have 2 things in common.
Recommended movie for you: Matrix

================================================================================
HOW TO RUN
================================================================================

python recommender.py

================================================================================
AUTHOR
================================================================================

Parham Quantum

================================================================================