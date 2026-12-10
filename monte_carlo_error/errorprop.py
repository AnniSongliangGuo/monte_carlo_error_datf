import numpy as np
from typing import List, Tuple #to have these two dtypes as an option
from collections.abc import Callable #function dtype

#plan for our inputs:
#our function takes another function along with inputs, X,Y,Z and so on
#X,Y,Z need to say whether they are normal, poisson, etc., and their "settings (mean, std, lambda...)" 
#our function goes through a for loop generating the distributions for these with numpy random 
#it inputs these into the propagating function and outputs the resulting data

#note to future self: IMPLEMENT DOCSTRINGS AND DTYPES!!!!

def prop_func(func: Callable,data: List[Tuple[str,float]],sample_size: int,seed: int) -> np.ndarray: #takes a error propagation function (func), and generates data from a list of criteria (data)
    #the amount of samples is (sample_size) and the random seed used is (seed)
    #we want it to accept a function, along with arguments for the inputs
    """
   Error propagating function using Monte Carlo simulation.

    Args:
        func (Callable): The function to error propagate on.
        data (List[Tuple[str,int]]): Information about the data to generate a distribution. It can generate normal, Poisson and constant distributions. 
            Can also sample from empirical data. 
            The data is a list with tuples indicating "normal", "poisson", "constant" or "empirical" in the string of the tuple. 
            The float part of the tuple takes information about the distribution to be generated (mean, std, lambda etc.).
        sample_size (int): Amount of samples to be generated.
        seed (int): Seed for the random number generator. 

    Returns:
        Numpy array with data from the error propagated function, on the basis of the inputted distribution data.

    Example:
        >>> def errorfunc(a,b):
        >>>     return a + b
        >>> prop_func(errorfunc, [("normal",0,1),("poisson",1)], 10, 42)
        [11.30471708 10.96001589 10.7504512  11.94056472 11.04896481 11.69782049 11.1278404 9.68375741 12.98319884 10.14695607]
    """
   
    rng = np.random.default_rng(seed) #seed for randomization
    all_data = np.empty(shape=(len(data),sample_size)) #we want to append the distributions to an array


    for i in range(len(data)): 
        dist_type = data[i][0] #distribution type

        #these are the following distributions, generated with numpy random
        if dist_type == "normal":
            samples = rng.normal(loc = data[i][1], scale=data[i][2], size=sample_size)
            all_data[i] = samples

        elif dist_type == "poisson":
            samples = rng.poisson(lam = data[i][1], size = sample_size)
            all_data[i] = samples

        elif dist_type == "constant":
            samples = np.full((1,sample_size),data[i][1])
            all_data[i] = samples

        elif dist_type == "empirical":
            samples = data[i][1]

            #we raise an error if the sample size doesn't match empirical data
            if len(samples) != sample_size:
                raise ValueError(f"Length of empirical data does not match sample_size. Empirical data has size={len(samples)} and sample_size has size={sample_size}.")
            
            all_data[i] = samples 

        else:
            raise ValueError(f"'{dist_type}' is unexpected in argument data. Expected string in data is 'normal', 'poisson', 'constant' or 'empirical'.")
    #print(all_data)
    #we now want to put our data into the function
    data_func = np.empty(shape=(sample_size))
    for i in range(sample_size):
       data_func[i] = func(*all_data[:,i])
    return data_func



#example inputs we want our function to take
input = [ ("normal", 10.0, 1.0), #normal distribution with mean 10 and std 1
         #("constant", 4), #constant, here with value 4
         ("poisson", 1), #poisson with lambda 1
        #("empirical", []) #empirical, for empirical data. The input should be a list or numpy array.

         ] 

def test_func(a,b): #example of what a propagation function could be
    y = a + b
    return y


print(prop_func(test_func,input,10,42)) #should generate 100 samples from our input distribution settings, based on seed 42, and give us results based on our test_func
