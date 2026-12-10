import numpy as np


#example inputs we want our function to take
input = [ ("normal", 0.0, 1.0), #normal distribution with mean 0 and std 1
         ("poisson", 1), #poisson with lambda 1
        ("constant", 5), #constant, here with value 5
        ("empirical", 0) #empirical, for empirical data. Right now 0

         ] 

#plan for our inputs:
#our function takes another function along with inputs, X,Y,Z and so on
#X,Y,Z need to say whether they are normal, poisson, etc., and their "settings" 
#our function goes through a for loop generating the distributions for these with numpy random 
#it inputs these into the function and outputs the result


def prop_func(a,b,x): #example of what a propagation function could be
    y = a*x + b
    return y

def carlofunc(func,arg): #takes a error propagation function (func), and generates data from a list (arg)
    #we want it to accept a function, along with arguments for the inputs
    rng = np.random.default_rng(10) #seed for randomization
    sample_size = 1_000 #amount of samples
    for i in range(len(arg)): 
        dist_type = arg[i][0] #distribution type

        #these are the following distributions
        if dist_type == "normal":
            samples = rng.normal(loc = arg[i][1], scale=arg[i][2], size=sample_size)

        elif dist_type == "poisson":
            samples = rng.poisson(lam = arg[i][1], size = sample_size)

        elif dist_type == "constant":
            samples = arg[i][1] * sample_size
