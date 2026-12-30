import numpy as np
import pandas as pd

label = ['a', 'b', 'c']
my_data = [10, 20, 30]
arr = np.array(my_data)
d = {'a': 10, 'b': 20, 'c': 30}
s = pd.Series(data=my_data, index=label)
print(s) # prints a    10 b    20 c    30 dtype: int64
print(pd.Series(arr)) # prints 0    10 1    20 2    30 dtype: int64
print(pd.Series(d)) # prints a    10 b    20 c    30 dtype: int64
print(pd.Series(arr, label)) # prints a    10 b    20 c    30 dtype: int64
print(pd.Series(data=[sum, print, len])) # prints 0    <built-in function sum> 1    <built-in function print> 2    <built-in function len> dtype: object
series1 = pd.Series([1, 2, 3, 4], index=['USA', 'Germany', 'USSR', 'Japan'])
print(series1) # prints USA        1 Germany    2 USSR       3 Japan      4 dtype: int64
series2 = pd.Series([1, 2, 5, 4], index=['USA', 'Germany', 'Italy', 'Japan'])
print(series2) # prints USA        1 Germany    2 Italy      5 Japan      4 dtype: int64
print(series1['USA']) # prints 1
print(series2['USA']) # prints 1
series3 = pd.Series(data=label)
print(series3) # prints 0    a 1    b 2    c dtype: object  
print(series1 + series2) # prints USA        2.0 Germany    4.0 Italy      NaN Japan      8.0 USSR       NaN dtype: float64
