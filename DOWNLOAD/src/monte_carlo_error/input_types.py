from typing import Any #any kind of variable
from collections.abc import Callable
import numpy as np

#commented out because the init file does it for us

#We make each class
class RandomInput:
    """Class representing random variables    
    """ 
    def sample(self, seed: np.random.Generator,size: int) -> Any:
        """Sample generating template.
            
        Parameters:
            seed (np.random.Generator): The random seed given to the data generation.

            size (int): The amount of samples to be generated."""
        ...

class Constant: #returns constants
    """
    Class representing constants.

    Attributes:
        constant (float): The constant that the data is generated as.
    """
    #you might not need to initialize for this one? it is just the constant after all
    # I changed my mind I feel it's nice to initialize
    def __init__(self:object, constant:float):
        """Initializes the object (constant)."""
        self.constant = constant

    def sample(self:object,seed:any,size:int) -> float:
        """
        Returns a numpy array with the constant as the sample.

        Parameters:
            seed (any): The random seed given to the data generation.

            size (int): The amount of samples to be generated.
        """
        return np.full(fill_value=self.constant,shape=size)

class Empirical: #bootstrap picks from data using random choice
    """
    Class representing empirical data.

    Attributes:
        data (list[float]): The empirical data provided from which to sample.
    """
    def __init__(self:object, data: list[float]):
        """Initializes the object (list with data)."""
        self.data = data

    def sample(self:object, seed: any, size: int) -> float:
        """
        Returns an array with randomly chosen datapoints from a list of data

        Parameters:
            seed (any): The seed used to generate samples. Default None gives a random sample each time.

            size (int): The amount of samples to be generated.        
        """
        return np.random.choice(self.data,size=size)


class Model(RandomInput): #should take a model and return samples using the model?
    """
    Class representing data generated from a model.
    
    Attributes:
        model (Callable): The model or function the data is generated from.
    """

    def __init__(self:object, model: Callable):
        """Initializes the object and the model."""
        self.model = model

    def sample(self, rng: np.random.Generator,size:int):
        """
        Returns an array with the sample generated from the model.

        Parameters: 
            seed (any): The seed used to generate samples. Default None gives a random sample each time.

            size (int): The amount of samples to be generated.
        """

        sample_list = np.array([])
        for i in range(size):
            sample = self.model(rng) #returns data using the model? and of a given size?
            sample_list = np.append(sample_list,sample)
        return sample_list
