#Four tasks:

#1. Define uncertain inputs
        #we make a list of certain inputs our function can take, like normal, poisson...
#2. Define function to propagate inputs through
        #we write out what the function normal is, poisson is, etc.
#3. Draw random input values
        #
#4. Compute function for each input


#different inputs we want our function to take
input = [ ("normal", 0.0, 1.0), #normal distribution with mean 0 and std 1
         ("poisson", 1), #poisson with lambda 1
        ("constant", 5), #constant, here with value 5
        ("empirical", 0) #empirical, for empirical data. Right now 0

         ] 