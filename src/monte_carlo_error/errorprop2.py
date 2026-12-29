import numpy as np
import random
from collections.abc import Callable #function dtype
from monte_carlo_error import input_types as inp
from monte_carlo_error.input_types import RandomInput

#plan for editing the propagation function:
#we import the randominputs as a type
#every time it needs a sample, we tell it to look into the classes in input_types instead
#the normal and poisson functions need to look at the model function instead
#and also something with RandomInput
#this means we might also rework the data paramerter's type?
#the data's type should probably then be list[class[seed]]

def prop_func(func: Callable, data: list[RandomInput], sample_size: int = 10_000, seed: any = None, echo: bool =False) -> np.ndarray[float]: #takes an error propagation function (func), and generates data from a list of criteria (data)

    """
   Error propagating function using Monte Carlo simulation.
   Takes a function and an input list with requirements for generating data, and outputs data for said function using the inputted list.
   Can set amount of desired datapoints, and a random seed for reproducibility. 

    **Parameters**:
        func *(Callable)*: The function to error propagate on.
            
        
        data *(List[Tuple[str,int]])*: 
            Information about the data to generate a distribution. 
            It can generate normal, Poisson, uniform and constant distributions. Can also sample from empirical data. 
            The data must be a list with tuples indicating "normal", "poisson", "uniform", "constant" or "empirical" in the string of the tuple.



        sample_size *(int)*: Amount of samples to be generated. Default 10_000. 

        
        seed *(int)|None*: Seed for the random number generator. Default None.

        bootstrap *(bool)*: If True, bootstrap samples from a given empirical dataset. Default False.

    **Returns**:
        Numpy array with data from the error propagated function, on the basis of the inputted distribution data.

    **Example**:
        >>> def errorfunc(a,b):
            return a + b

        >>> prop_func(errorfunc, [("normal",0,1),("poisson",1)], 10, 42)

        [11.30471708 10.96001589 10.7504512  11.94056472 11.04896481 11.69782049 11.1278404 9.68375741 12.98319884 10.14695607]
    """
   
    np.random.seed(seed) #seed for randomization
    all_data = np.empty(shape=(len(data),sample_size)) #we want to append the data distributions to an array


    for i in range(len(data)): #we go through the tuples list
        sample_list = np.array([])
        for j in range(sample_size):
            sample = data[i].sample(seed) #should now use the method sample from whatever input type it is and get this seed
            sample_list = np.append(sample_list,sample)
        all_data[i] = sample_list

    if echo == False:
        #we now want to put our data into the function
        data_func = np.empty(shape=(sample_size))
        for i in range(sample_size):
            data_func[i] = func(*all_data[:,i])
        return data_func
    elif echo == True:
        return all_data
    else:
        raise TypeError(f"Expected variable to be either True or False, not {type(echo)}")


def f(x):
    return x

list = [1,2,3,4,6]
def exponential(rng: np.random.Generator) -> float:
    return np.random.exponential(10)

data = [inp.Constant(10),inp.Empirical(list),inp.Model(exponential)]
print(prop_func(f,data=data,sample_size=5,echo=True))