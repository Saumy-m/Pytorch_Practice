import torch
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
print(torch.__version__)

# There are different Types of Tensors

## Scalar Tensors:
scalar = torch.tensor(7) # a tensor of 1x1 dimension with a value of 7 within it

# print(scalar) # prints the tensor as a whole

## NOTE: Another way of printing a tensor object as such is to just write then variable name alone
scalar

print(scalar.ndim) # prints the dimension of the tensor

print(scalar.item()) # prints the value of the tensor

print(scalar.shape) # returns the shape of the tensor


