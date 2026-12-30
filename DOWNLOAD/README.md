# A Python Package for ease-of-use Uncertainty Propagation

## Why monte_carlo_error exists
This package is for easier errorpropagation. Analytical errorpropagation requires a differentiable function and normal-distributed data to be accurate, which isn't needed with monte carlo simulation.

With this package, the user will be able to generate a set of data, errorpropagate it, and find an uncertainty on the new data.

## Installation
1. Download the folder "DOWNLOAD". You can delete project-exercises.ipynb, media/ and instruction-part3.md
2. Activate the environment the package will be installed in. The environment will need the package numpy (version 2.5.4 works)
3. Navigate to the downloaded folder (MandatoryProject)
4. Install the package with command "pip install -e"

## Main API
The use of the package is split into two parts:
1. Writing a list with requirements for data using the classes provided
2. Using the propagation function called prop_func to generate and propagate the data

### 1. Requirements for data
To errorpropagate, the function needs data. This data will be generated in the prop_func function, based on a list of classes you provide it. There are some preset model generations:

- Constant($x$): Will generate an array of constant data with value $x$
- Empirical($X$): Will generate an array of data bootstrapped from the list $X$
- Normal($x,y$): Will generate an array of data picked from a normal distribution with mean $x$ and std $y$
- Poisson($x$): Will generate an array of data picked from a Poisson distribution with lambda $x$
- Uniform($x,y$): Will generate an array of data picked from an uniform distribution from $x$ to $y$

write a little overview of the main things the user would interact with from your package:
- what is your equivalent of the `RandomInput` blueprint?
- what kinds of inputs do you provide and what do they do?
- what is your propagation function and how does it work?

## Minimal Example
construct a little coding example that shows your user how to quickly get started in practice.
Put it in a code-block to render nicely such as:
"```python
from yourpackage import ...
# your example ...
```"