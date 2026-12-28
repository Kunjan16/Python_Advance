import numpy as np
arr = np.arange(0,11)
print(arr[0]) # prints 0
print(arr[1:5]) # prints [1 2 3 4]
arr_copy = arr.copy()
print(arr_copy) # prints [ 0  1  2  3  4  5  6  7  8  9 10]
arr_copy[0:5] = 100
print(arr_copy) # prints [100 100 100 100 100   5   6   7   8   9  10]
print(arr) # prints [ 0  1  2  3  4  5  6  7  8  9 10]

arr_2d = np.array([[5,10,15],[20,25,30],[35,40,45]])
print(arr_2d[1][1]) # prints 25
print(arr_2d[1,1]) # prints 25
print(arr_2d[:2,1:]) # prints [[10 15]
                     #          [25 30]]    
print(arr_2d[1:,:]) # prints [[20 25 30]
                     #          [35 40 45]]


arr = np.arange(1,11)
print(arr) # prints [ 1  2  3  4  5  6  7  8  9 10]
print(arr > 5) # prints [False False False False False  True  True  True  True  True]
bool_arr = arr > 5
print(bool_arr) # prints [False False False False False  True  True  True  True  True]
print(arr[bool_arr]) # prints [ 6  7  8  9 10]

print(arr[arr > 5]) # prints [ 6  7  8  9 10]


new_2d_arr = np.arange(50).reshape(5,10)
print(new_2d_arr) # prints [[ 0  1  2  3  4  5  6  7  8  9]
                  #          [10 11 12 13 14 15 16 17 18 19]
                    #          [20 21 22 23 24 25 26 27 28 29]
                    #          [30 31 32 33 34 35 36 37 38 39]
                    #          [40 41 42 43 44 45 46 47 48 49]]

print(new_2d_arr[1:3,3:5]) # prints [[13 14]
                              #          [23 24]]                


arr = np.arange(1,11)
print(arr) # prints [ 1  2  3  4    5  6  7  8  9 10]

print(arr + arr) # prints [ 2  4  6  8 10 12 14 16 18 20]
print(arr - arr) # prints [0 0 0 0 0 0 0 0 0 0]
print(arr * arr) # prints [ 1  4  9 16 25 36 49 64 81 100]
print(arr + 100) # prints [101 102 103 104 105 106 107 108 109 110]
print(arr ** 2) # prints [  1   4   9  16  25  36  49  64  81 100]
print(arr - 100) # prints [-99 -98 -97 -96 -95 -94 -93 -92 -91 -90]
print(arr / arr) # prints [1. 1. 1. 1. 1. 1. 1. 1. 1. 1.]
print(np.sqrt(arr)) # prints [1.         1.41421356 1.73205081 2.         2.23606798 2.44948974 2.64575131 2.82842712 3.         3.16227766]        
print(np.max(arr)) # prints 10
print(np.min(arr)) # prints 1
print(np.mean(arr)) # prints 5.5
print(np.std(arr)) # prints 2.8722813232690143
