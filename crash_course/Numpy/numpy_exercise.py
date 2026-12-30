import numpy as np
list = [0] * 10
print(list) # prints [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
print(np.array(list)) # prints [0 0 0 0 0 0 0 0 0 0]
print(np.zeros(10)) # prints [0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
print(np.ones(10)) # prints [1. 1. 1. 1. 1. 1. 1. 1. 1. 1.]
print(np.ones(10) * 5) # prints [5. 5. 5. 5. 5. 5. 5. 5. 5. 5.]
print(np.arange(10,51)) # prints [10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50]
print(np.arange(10,51,2)) # prints [10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40 42 44 46 48 50]
print(np.arange(0, 9).reshape(3, 3)) # prints [[0 1 2] [3 4 5] [6 7 8]]
print(np.eye(3)) # prints [[1. 0. 0.] [0. 1. 0.] [0. 0. 1.]]
print(np.random.rand(1)) # prints a random number between 0 and 1
print(np.random.randn(25)) # prints 25 random numbers from a standard normal distribution
print(np.arange(1, 101).reshape(10, 10) / 100) # prints a 10x10 array with values from 0.01 to 1.00
print(np.linspace(0.1, 1, 100)) # prints 100 evenly spaced numbers between 0.1 and 1
print(np.linspace(0, 1, 20)) # prints 20 evenly spaced numbers between 0 and 1
mat = np.arange(1, 26).reshape(5, 5)
print(mat) # prints [[ 1  2  3  4  5] [ 6  7  8  9 10] [11 12 13 14 15] [16 17 18 19 20] [21 22 23 24 25]]
print(mat[2:, 1:]) # prints [[12 13 14 15] [17 18 19 20] [22 23 24 25]]
print(mat[3, 4]) # prints 20
print(mat[:3, 1:2]) # prints [[ 2] [ 7] [12]]
print(mat[4, :]) # prints [21 22 23 24 25]
print(mat[-1, :]) # prints [21 22 23 24 25]
print(mat[3:, :]) # prints [[16 17 18 19 20] [21 22 23 24 25]]
print(mat.sum()) # prints 325
print(mat.mean()) # prints 13.0
print(mat.std()) # prints 7.211102550927978
print(mat.sum(axis=0)) # prints [55 60 65 70 75]
print(mat.sum(axis=1)) # prints [15 40 65 90 115]
