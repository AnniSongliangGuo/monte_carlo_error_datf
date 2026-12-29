from typing import Any #any kind of variable
import numpy as np
import random

class RandomInput:
    """Class representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        ...

class Constant:
    """
    Class representing constants.
    """
    #you might not need to initialize for this one? it is just the constant after all
    # I changed my mind I feel it's nice to initialize
    def __init__(self:object, constant:float):
        """Initializes the object (constant)."""
        self.constant = constant

    def sample(self:object) -> float:
        """
        Returns the constant as the sample.
        """
        return self.constant

class Empirical:
    """
    Class representing empirical data.
    """
    def __init__(self:object, data: list[float]):
        """Initializes the object."""
        self.data = data

    def sample(self:object, rng: any) -> float:
        """Returns a random datapoint from a list of data"""
        random.seed(rng)
        return random.choice(self.data)

