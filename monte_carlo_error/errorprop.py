import numpy as np

#plan for our inputs:
#our function takes another function along with inputs, X,Y,Z and so on
#X,Y,Z need to say whether they are normal, poisson, etc., and their "settings (mean, std, lambda...)" 
#our function goes through a for loop generating the distributions for these with numpy random 
#it inputs these into the propagating function and outputs the resulting data

def carlofunc(func,arg,size,seed): #takes a error propagation function (func), and generates data from a list of criteria (arg)
    #the amount of samples is (size) and the random seed used is (seed)
    #we want it to accept a function, along with arguments for the inputs

    rng = np.random.default_rng(seed) #seed for randomization
    sample_size = size #amount of samples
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

    #print(all_data)
    #we now want to put our data into the function
    data_func = np.empty(shape=(sample_size))
    for i in range(sample_size):
       data_func[i] = func(*all_data[:,i])
    
    return data_func




#example inputs we want our function to take
input = [ ("normal", 10.0, 1.0), #normal distribution with mean 10 and std 1
         ("constant", 4), #constant, here with value 4
         ("poisson", 1), #poisson with lambda 1
        #("empirical", []) #empirical, for empirical data. The input should be a list or numpy array.

         ] 

def test_func(x,a,b): #example of what a propagation function could be
    y = a*x + b
    return y

print(carlofunc(test_func,input,100,42)) #should generate 100 samples from our input distribution settings, based on seed 42, and give us results based on our test_func
