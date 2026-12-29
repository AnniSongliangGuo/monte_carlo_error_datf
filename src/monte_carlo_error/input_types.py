from typing import Any # import a type hint that allows any kind of variable type
import numpy as np

class RandomInput:
    """Class representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        ... # leave unspecified - this is going to be different across different kinds of inputs
