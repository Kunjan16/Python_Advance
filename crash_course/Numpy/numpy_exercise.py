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