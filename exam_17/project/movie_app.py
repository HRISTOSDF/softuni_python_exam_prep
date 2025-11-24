from project.movie_specification.movie import Movie
from project.user import User


class MovieApp:
    def __init__(self):
        self.movies_collection: list[Movie] = []
        self.users_collection: list[User] = []


    def register_user(self,username: str, age: int):
        if self._search_user_in_collection(username) is not None:
            raise Exception("User already exists!")
        new_user = User.create_user(username, age)
        self.users_collection.append(new_user)
        return f"{username} registered successfully."

    def upload_movie(self,username: str, movie: Movie):
        current_user = self._search_user_in_collection(username)
        if current_user is None:
            raise Exception("This user does not exist!")
        if not movie.is_owner(current_user):
            raise Exception(f"{username} is not the owner of the movie {movie.title}!")
        if self._search_movie_in_collection(movie.title) is not None:
            raise Exception("Movie already added to the collection!")
        self.movies_collection.append(movie)
        current_user.add_movie_owned(movie)
        return f"{username} successfully added {movie.title} movie."

    def edit_movie(self,username: str, movie: Movie, **kwargs):
        current_user = self._search_user_in_collection(username)
        if movie not in self.movies_collection:
            raise Exception(f"The movie {movie.title} is not uploaded!")
        if not movie.is_owner(current_user):
            raise Exception(f"{username} is not the owner of the movie {movie.title}!")
        for attribute, value in kwargs.items():
            setattr(movie,attribute,value)
        return f"{username} successfully edited {movie.title} movie."

    def delete_movie(self,username: str, movie: Movie):
        current_user = self._search_user_in_collection(username)
        if movie not in self.movies_collection:
            raise Exception(f"The movie {movie.title} is not uploaded!")
        if not movie.is_owner(current_user):
            raise Exception(f"{username} is not the owner of the movie {movie.title}!")
        self.movies_collection.remove(movie)
        current_user.delete_move_owned(movie)
        return f"{username} successfully deleted {movie.title} movie."


    def like_movie(self, username: str, movie: Movie):
        current_user = self._search_user_in_collection(username)
        if movie.is_owner(current_user):
            raise Exception(f"{username} is the owner of the movie {movie.title}!")
        if current_user.already_liked_movie(movie):
            raise Exception(f"{username} already liked the movie {movie.title}!")
        movie.increment_likes()
        current_user.add_movie_liked(movie)
        return f"{username} liked {movie.title} movie."

    def dislike_movie(self, username: str, movie: Movie):
        current_user = self._search_user_in_collection(username)
        if not current_user.already_liked_movie(movie):
            raise Exception(f"{username} has not liked the movie {movie.title}!")
        movie.reduce_likes()
        current_user.remove_movie_liked(movie)
        return f"{username} disliked {movie.title} movie."

    def display_movies(self):
        if not self.movies_collection:
            return "No movies found."
        result = []
        sorted_movies = sorted(self.movies_collection, key= lambda movie: (-movie.year, movie.title))

        for m in sorted_movies:
            result.append(m.details())

        return "\n".join(result)

    def __str__(self):
        result = []
        users = self._get_usernames()
        if users:
            result.append(f"All users: {', '.join(users)}")
        else:
            result.append("All users: No users.")

        movie_titles = self._get_movie_titles()
        if movie_titles:
            result.append(f"All movies: {', '.join(movie_titles)}")
        else:
            result.append("All movies: No movies.")

        return "\n".join(result)

    def _search_movie_in_collection(self,movie_title):
        return next((m for m in self.movies_collection if m.title == movie_title),None)

    def _get_movie_titles(self):
        return [m.title for m in self.movies_collection]

    def _get_usernames(self):
        return [user.username for user in self.users_collection]

    def _search_user_in_collection(self, username):
        return next((user for user in self.users_collection if user.username == username),None)

