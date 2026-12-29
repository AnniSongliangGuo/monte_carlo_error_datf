import numpy as np

class Normal:
    def __init__(self:object,mean:float,std:float):
        self.mean = mean
        self.std = std

    def sample(self:object,seed:any) -> float:
        return np.random.normal(self.mean,self.std)

class Poisson:
    def __init__(self:object, lam: float):
        self.lam = lam

    def sample(self:object, seed:any) -> float:
        return np.random.poisson(self.lam)

class Uniform:
    def __init__(self:object, min_value:float, max_value: float):
        self.minval = min_value
        self.maxval = max_value

    def sample(self:object,seed:any) -> float:
        return np.random.uniform(self.minval,self.maxval)