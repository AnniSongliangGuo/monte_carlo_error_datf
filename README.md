# A python package for ease-of-use uncertainty propagation

## Why monte_carlo_error exists
This package is for easier errorpropagation. Analytical errorpropagation requires a differentiable function and normal-distributed data to be accurate, which isn't needed with monte carlo simulation.

With this package, the user will be able to generate a set of data, errorpropagate it, and find an uncertainty on the new data.

## Installation
1. Download the folder named *DOWNLOAD*. You shouldn't need any other folders.
2. Activate the environment the package will be installed in. The environment will need the package numpy (version 2.5.4 works)
3. Navigate to the folder *DOWNLOAD*.
4. Install the package with command `pip install -e .`.

## Main API
The use of the package is split into two parts:
1. Writing a list with requirements for data using the classes provided
2. Using the propagation function called `prop_func` to generate and propagate the data

### 1. Requirements for data
To errorpropagate, the function needs data. This data will be generated in the prop_func function, based on a list of classes you provide it. There are some preset model generations:

- `Constant(x)`: Will generate an array of constant data with value `x`
- `Empirical(X)`: Will generate an array of data bootstrapped from the list `X`
- `Normal(x,y)`: Will generate an array of data picked from a normal distribution with mean `x` and std `y`
- `Poisson(x)`: Will generate an array of data picked from a Poisson distribution with lambda `x`
- `Uniform(x,y)`: Will generate an array of data picked from an uniform distribution from `x` to `y`
- `Model(func)`: Will generate an array of data using a user-defined function/distribution. The function needs to have a random number generator.

### 2. Propagating using `prop_func()`
The propagation function takes a function and the list of data requirements. It generates data from the list of requirements, and inputs it into the given function. It outputs the resulting, propagated data. 

The seed used to generate data and the data size can be manually changed for reproducibility. If just the list of data is desired, it is outputted by `prop_func()` by setting `echo` to `True`.

## Example
``` python
import monte_carlo_error as mce #the monte carlo package
import numpy as np #here, the numpy.random generators are used to generate the distributions

def expfunc(rng:np.random.Generator): #example of a model distribution
    return rng.exponential(10)

list = [2, 5.5 ,3, 7] #list of empirical data
data = [mce.Empirical(list),mce.Model(expfunc)]

def testfunc(a,b): #function to propagate on
    return a + b

print(mce.prop_func(testfunc,data,sample_size=5,echo=True,seed=42)) #echo is set to True, so only the generated dataset is returned.

>>> [[ 3.          7.          2.          3.          3.        ]
    [24.04208604 23.36189656 23.84761     2.7979429   0.864374  ]]

```
