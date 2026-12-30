import numpy as np

class Normal:
    """
    Class representing the normal distribution. 

    Attributes:
        mean (float): The mean of the generated normal distribution.
        std (float): The standard deviation of the generated normal distribution.
    """
    def __init__(self:object,mean:float,std:float):
        """Initializes the object and its attributes.
        """
        self.mean = mean
        self.std = std

    def sample(self:object,rng:np.random.Generator,size:int) -> float:
        """Returns samples from a normal distribution based on object attributes."""
        return rng.normal(self.mean,self.std,size=size)

class Poisson:
    """Class representing the Poisson distribution.
    
    Attributes:
        lam (float): Lambda for the generated Poisson distribution.
    """
    def __init__(self:object, lam: float):
        """Initializes the object and its attributes."""
        self.lam = lam

    def sample(self:object, rng:np.random.Generator,size:int) -> float:
        """Returns samples from a Poisson distribution based on lambda."""
        return rng.poisson(self.lam,size=size)

class Uniform:
    """
    Class representing the uniform distribution

    Attributes:
        min_value: The minimum value the distribution samples from
        max_value: The maximum value the distribution samples from
    
    """
    def __init__(self:object, min_value:float, max_value: float):
        """Initializes the object and its attributes."""
        self.minval = min_value
        self.maxval = max_value

    def sample(self:object,rng:np.random.Generator,size:int) -> float:
        """Returns a sample based on the uniform distribution, and the specified min- and max-value."""
        return rng.uniform(self.minval,self.maxval,size=size)