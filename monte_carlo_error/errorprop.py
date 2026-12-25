import numpy as np
import random
from collections.abc import Callable #function dtype

#plan for our inputs:
#our function takes another function along with input data, (X,Y,Z) and so on
#X,Y,Z needs to say whether they are normal, poisson, etc., and their "settings" (normal must inculde (mean, std), poisson must include lambda...)
#our function goes through a for loop generating the distributions for the distribution data with numpy random 
#it inputs the data into the function we are error propagating and outputs the resulting data

def prop_func(func: Callable,data: list[tuple[str,float]],sample_size: int = 10_000,seed: int|None = None, bootstrap: bool = False) -> np.ndarray[float]: #takes an error propagation function (func), and generates data from a list of criteria (data)
    #the amount of samples is (sample_size) and the random seed used is (seed)
    #we want it to accept a function, along with arguments for the inputs

    #some docstring text:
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
   
    rng = np.random.default_rng(seed) #seed for randomization
    all_data = np.empty(shape=(len(data),sample_size)) #we want to append the data distributions to an array


    for i in range(len(data)): #we go through the tuples list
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
            if bootstrap == False:
                samples = data[i][1]
            elif bootstrap == True:
                samples = np.array([])
                random.seed(seed)
                for j in range(sample_size):
                    sample_data = random.choice(data[i][1])
                    samples = np.append(samples,sample_data)
            else:
                raise ValueError(f"random was not set to True or False.")

            #we raise an error if the sample size doesn't match empirical data
            if len(samples) != sample_size:
                raise ValueError(f"Length of empirical data does not match sample_size. Empirical data has size={len(samples)} and sample_size has size={sample_size}.")
            
            all_data[i] = samples 

        elif dist_type == "uniform": #added a uniform data type
            samples = rng.uniform(data[i][1],data[i][2], size=sample_size)
            all_data[i] = samples

        else: #raise error if it is none of those types
            raise ValueError(f"'{dist_type}' is unexpected in argument data. Expected data distributions are 'normal', 'poisson', 'constant' or 'empirical'.")
    #print(all_data)

    #we now want to put our data into the function
    data_func = np.empty(shape=(sample_size))
    for i in range(sample_size):
       data_func[i] = func(*all_data[:,i])
    return data_func
