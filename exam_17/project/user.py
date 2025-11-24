from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from project.movie_specification.movie import Movie




class User:
    MIN_REQUIREMENT_AGE = 6

    def __init__(self, username: str, age: int):
        self.username = username
        self.age = age
        self.movies_liked: list["Movie"] = []
        self.movies_owned: list["Movie"] = []

    @property
    def username(self):
        return self.__username

    @username.setter
    def username(self, value):
        if not value.strip():
            raise ValueError("Invalid username!")
        self.__username = value
        
    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if value < self.MIN_REQUIREMENT_AGE:
            raise ValueError("Users under the age of 6 are not allowed!")
        self.__age = value

    def owns_movie(self,movie:"Movie"):
        return movie in self.movies_owned

    def add_movie_liked(self, movie: "Movie"):
        self.movies_liked.append(movie)

    def add_movie_owned(self, movie: "Movie"):
        self.movies_owned.append(movie)

    def delete_move_owned(self,movie: "Movie"):
        self.movies_owned.remove(movie)

    def already_liked_movie(self, movie: "Movie"):
        return movie in self.movies_liked

    def remove_movie_liked(self,movie: "Movie"):
        self.movies_liked.remove(movie)


    @classmethod
    def create_user(cls, username: str, age: int):
        return cls(username, age)

    def __str__(self):
        result = [f"Username: {self.username}, Age: {self.age}", "Liked movies:"]

        if not self.movies_liked:
            result.append("No movies liked.")
        else:
            for movie in self.movies_liked:
                result.append(movie.details())

        result.append("Owned movies:")
        if not self.movies_owned:
            result.append("No movies owned.")
        else:
            for movie in self.movies_owned:
                result.append(movie.details())

        return "\n".join(result)















