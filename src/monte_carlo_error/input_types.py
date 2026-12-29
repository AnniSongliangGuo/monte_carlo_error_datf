from typing import Any #any kind of variable
import numpy as np

class RandomInput:
    """Class representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        ...

class Constant:
    """
    Class representing constants.
    """
    #you might not need to initialize for this one? it is just the constant after all
    # def __init__(self:object, constant:float):
    #     self.constant = constant

    def sample(self:object, constant:float) -> float:
        """
        Returns the constant as the sample.
        """
        return constant
