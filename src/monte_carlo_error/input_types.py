from typing import Any #any kind of variable
from collections.abc import Callable
import numpy as np
import random

#We make each class
class RandomInput:
    """Class representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        ...

class Constant: #returns constants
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

class Empirical: #bootstrap picks from data using random choice
    """
    Class representing empirical data.
    """
    def __init__(self:object, data: list[float]):
        """Initializes the object."""
        self.data = data

    def sample(self:object, seed: any) -> float:
        """Returns a random datapoint from a list of data"""
        random.seed(seed)
        return random.choice(self.data)


class Model: #should take a model and return samples using the model?
    def __init__(self:object, model: Callable):
        self.model = model

    def sample(self, seed: np.random.Generator):
        return self.model(seed) #returns data using the model?
