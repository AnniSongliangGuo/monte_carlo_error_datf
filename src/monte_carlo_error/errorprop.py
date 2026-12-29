# import numpy as np
# from collections.abc import Callable #function dtype
# from monte_carlo_error.input_types import RandomInput
#commenting this out because i put it all in the __init__.py file

#plan for editing the propagation function:
#we import the randominputs as a type
#every time it needs a sample, we tell it to look into the classes in input_types instead
#the normal and poisson functions need to look at the model function instead
#and also something with RandomInput
#this means we might also rework the data paramerter's type?
#the data's type should probably then be list[class[seed]]

def prop_func(func: Callable, data: list[RandomInput], sample_size: int = 10_000, seed: any = None, echo: bool =False) -> np.ndarray[float]: #takes an error propagation function (func), and generates data from a list of criteria (data)

    """
    Errorpropagation function using Monte Carlo simulation. 
    
    Takes a function and an input list with requirements for data generation, and outputs propagated data using inputdata.

    Parameters:
        func (Callable): The function to errorpropagate on.

        data (list[RandomInput]): Information about the data to generate a distribution.

        sample_size (int): Amount of data to be generated. Default 10_000

        seed (int|None): Seed for the random number generator. Default None generates a random outcome each time

        echo (bool): If True, echo will make the function output the generated data. Default False.
    
    Returns:
        Numpy array with data from the error propagated function, on the basis of the inputted distribution data.

    Example:
        >>> import monte_carlo_error as mce
        >>> list = [2,5.5,3,7]
        >>> data = [mce.Empirical(list),mce.Constant(2.5)]
        >>> mce.prop_func(testfunc,data,sample_size=11,echo=False)
        [5.5 4.5 8.  4.5 5.5 8.  4.5 8.  9.5 5.5 8. ]
        

    """
   
    np.random.seed(seed) #seed for randomization
    all_data = np.empty(shape=(len(data),sample_size)) #we want to append the data distributions to an array

    if type(data) != list:
        raise TypeError(f"Expected data to be of type list, not {type(data)}")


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
