import numpy as np


#example inputs we want our function to take
input = [ #("normal", 0.0, 1.0), #normal distribution with mean 0 and std 1
         ("poisson", 1), #poisson with lambda 1
        ("constant", 5), #constant, here with value 5
        #("empirical", []) #empirical, for empirical data. The input should be a list or numpy array.

         ] 

#plan for our inputs:
#our function takes another function along with inputs, X,Y,Z and so on
#X,Y,Z need to say whether they are normal, poisson, etc., and their "settings" 
#our function goes through a for loop generating the distributions for these with numpy random 
#it inputs these into the function and outputs the result


def test_func(a,b): #example of what a propagation function could be
    y = a + b
    return y

def carlofunc(func,arg): #takes a error propagation function (func), and generates data from a list (arg)
    #we want it to accept a function, along with arguments for the inputs
    rng = np.random.default_rng(10) #seed for randomization
    sample_size = 1_0 #amount of samples
    all_data = np.empty(shape=(len(arg),sample_size)) #we want to append the distributions to an array


    for i in range(len(arg)): 
        dist_type = arg[i][0] #distribution type

        #these are the following distributions, generated with numpy random
        if dist_type == "normal":
            samples = rng.normal(loc = arg[i][1], scale=arg[i][2], size=sample_size)
            all_data[i] = samples

        elif dist_type == "poisson":
            samples = rng.poisson(lam = arg[i][1], size = sample_size)
            all_data[i] = samples

        elif dist_type == "constant":
            samples = np.full((1,sample_size),arg[i][1])
            all_data[i] = samples

        elif dist_type == "empirical":
            samples = arg[i][1]
            all_data[i] = samples #note: the empirical has a certain amount of samples already. This won't work if sample size and empirical data is different

    print(all_data)
    #we now want to put our data into the function
    data_func = np.empty(shape=(sample_size))
    for i in range(sample_size):
       data_func[i] = func(*all_data[:,i])
    print(data_func)



carlofunc(test_func,input)
