from abc import ABC, abstractmethod
from project.user import User


class Movie(ABC):
    MIN_YEAR =  1888


    def __init__(self, title: str, year: int, owner: User, age_restriction: int):
        self.title = title
        self.year = year
        self.owner: User = owner
        self.age_restriction = age_restriction
        self.likes: int = 0

    @property
    def title(self):
        return self.__title

    @title.setter
    def title(self, value):
        if not value.strip():
            raise ValueError("The title cannot be empty string!")
        self.__title = value
        
        
    @property
    def year(self):
        return self.__year

    @year.setter
    def year(self, value):
        if value < self.MIN_YEAR:
            raise ValueError("Movies weren't made before 1888!")
        self.__year = value
        
        
        
    @property
    def owner(self):
        return self.__owner
    
    @owner.setter
    def owner(self, value):
        if not isinstance(value, User):
            raise ValueError("The owner must be an object of type User!")
        self.__owner = value

    @property
    def age_restriction(self):
        return self.__age_restriction

    @age_restriction.setter
    def age_restriction(self, value):
        if value < self.current_movie_restriction:
            raise ValueError(f"{self.__class__.__name__} movies must be restricted for audience under {self.current_movie_restriction} years!")
        self.__age_restriction = value

    def is_owner(self, user: User):
        return self.owner.username == user.username

    def increment_likes(self):
        self.likes += 1

    def reduce_likes(self):
        self.likes -= 1

    @property
    @abstractmethod
    def current_movie_restriction(self):
        pass



    def details(self):
        return f"{self.__class__.__name__} - Title:{self.title}, Year:{self.year}, Age restriction:{self.age_restriction}, Likes:{self.likes}, Owned by:{self.owner.username}"
