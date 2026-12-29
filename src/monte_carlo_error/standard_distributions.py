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
