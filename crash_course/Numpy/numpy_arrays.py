my_list = [1,2,3]
import numpy as np
my_array = np.array(my_list)
print(my_array) # prints [1 2 3]

my_matrix = [[1,2,3],[4,5,6],[7,8,9]]
my_matrix_array = np.array(my_matrix)
print(my_matrix_array) # prints [[1 2 3]
                        #          [4 5 6]
                        #          [7 8 9]]

print(np.arange(0,10)) # prints [0 1 2 3 4 5 6 7 8 9]
print(np.arange(0,10,2)) # prints [0 2 4 6 8]
print(np.zeros(3)) # prints [0. 0. 0.]
print(np.zeros((5,5))) # prints [[0. 0. 0. 0. 0.]
                        #          [0. 0. 0. 0. 0.] 
                        #         [0. 0. 0. 0. 0.]
                        #          [0. 0. 0. 0. 0.]
                        #          [0. 0. 0. 0. 0.]]

print(np.zeros((2,3))) # prints [[0. 0. 0.]
                        #          [0. 0. 0.]]
                        # 


print(np.ones((3,4))) # prints [[1. 1. 1. 1.]
                #          [1. 1. 1. 1.]    
                #         [1. 1. 1. 1.]]                                     


print(np.linspace(0,5,10)) # prints [0.         0.55555556 1.11111111 1.66666667 2.22222222 2.77777778 3.33333333 3.88888889 4.44444444 5.        ] 


print(np.eye(4)) # prints [[1. 0. 0. 0.]
                #          [0. 1. 0. 0.]
                #          [0. 0. 1. 0.]
                #          [0. 0. 0. 1.]]


print(np.random.rand(5)) # prints [0.5488135  0.71518937 0.60276338 0.54488318 0.4236548 ]
print(np.random.rand(5,5)) # prints [[0.64589411 0.43758721 0.891773   0.96366276 0.38344152]
                        #          [0.79172504 0.52889492 0.56804456 0.92559664 0.07103606]
                        #          [0.0871293  0.0202184  0.83261985 0.77815675 0.87001215]
                        #          [0.97861834 0.79915856 0.461 47936 0.78052918 0.11827443]
                        #          [0.63992102 0.14335329 0.94466892 0.52184832 0.41466194]]    


print(np.random.randn(5)) # prints [-0.4123037   0.04105985  1.05712223  0.82254491 -1.22084365]

print(np.random.randint(1,100)) # prints 26

print(np.random.randint(1,100,10)) # prints [ 9  3  2  6  8  5  7 10  4  1]

arr = np.random.randint(1,100,25)
print(arr.reshape(5,5)) # prints [[ 9  3  2  6  8]
                        #          [ 5  7 10  4  1] 
                        #         [ 9  3  2  6  8]
                        #          [ 5  7 10  4  1]
                        #         [ 9  3  2  6  8]]


print(arr.max()) # prints 10
print(arr.min()) # prints 1
print(arr.argmax()) # prints 7
print(arr.argmin()) # prints 9
print(arr.shape) # prints (25,)
print(arr.reshape(5,5).shape) # prints (5, 5)
print(arr.dtype) # prints int32
print(arr) # prints [ 9  3  2  6  8  5  7 10  4  1  9  3  2  6  8  5  7 10  4  1 9 3 2 6]                        