import numpy as np #allegedly putting things here means we don't need to put them into the other python files?
from collections.abc import Callable
from typing import Any

from . import input_types

from .input_types import Constant #want to be able to call our data types from the package
from .input_types import Empirical
from .input_types import Model
from .input_types import RandomInput

from . import errorprop2
from .errorprop2 import prop_func