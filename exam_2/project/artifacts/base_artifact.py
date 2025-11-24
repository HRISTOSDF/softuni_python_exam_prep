from abc import ABC,abstractmethod


class BaseArtifact(ABC):
    MIN_VALID_PRICE = 0.0
    MIN_REQUIRED_SPACE = 1
    MAX_REQUIRED_SPACE = 1000


    def __init__(self, name: str, price: float, space_required: int):
        self.name = name
        self.price = price
        self.space_required = space_required


    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Artifact name cannot be null or empty!")
        self.__name = value
        
    @property
    def price(self):
        return self.__price 
    
    @price.setter
    def price(self, value):
        if value <= BaseArtifact.MIN_VALID_PRICE:
            raise ValueError("Artifact price should be more than 0.0!")
        self.__price = value
        
        
        
    @property
    def space_required(self):
        return self.__space_required
    
    @space_required.setter
    def space_required(self, value):
        if not BaseArtifact.MIN_REQUIRED_SPACE <= value <= BaseArtifact.MAX_REQUIRED_SPACE:
            raise ValueError("Space required for the artifact exhibition must be between 1 and 1000!")
        self.__space_required = value


    @abstractmethod
    def artifact_information(self):
        pass
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        