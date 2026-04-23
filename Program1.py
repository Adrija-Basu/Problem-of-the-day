
reviews = [
    {"movie": "Inception", "user": "alice", "rating": 9},
    {"movie": "Dune", "user": "bob", "rating": 8},
    {"movie": "Inception", "user": "bob", "rating": 7},
    {"movie": "Interstellar", "user": "alice", "rating": 10},
    {"movie": "Dune", "user": "charlie", "rating": 9},
    {"movie": "Interstellar", "user": "charlie", "rating": 8},
]

movie_ratings = {}

for review in reviews:
    movie = review["movie"]
    rating = review["rating"]
    
    if movie not in movie_ratings:
        movie_ratings[movie] = []
    
    movie_ratings[movie].append(rating)

avg_ratings = {
    movie: sum(ratings) / len(ratings)
    for movie, ratings in movie_ratings.items()
}


top_movie = max(avg_ratings, key=avg_ratings.get)


must_watch = [
    movie for movie, avg in avg_ratings.items()
    if avg >= 8.5
]

user_best = {}

for review in reviews:
    user = review["user"]
    
    if user not in user_best or review["rating"] > user_best[user]["rating"]:
        user_best[user] = {
            "movie": review["movie"],
            "rating": review["rating"]
        }

user_favs = {
    user: data["movie"]
    for user, data in user_best.items()
}

print("avg_ratings =", avg_ratings)
print("top_movie   =", top_movie)
print("must_watch  =", must_watch)
print("user_favs   =", user_favs)