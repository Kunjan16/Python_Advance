import numpy as np
import pandas as pd

from numpy.random import randn
np.random.seed(101) #we can set the seed to get the same random numbers every time we run the code
df = pd.DataFrame(randn(5, 4), index='A B C D E'.split(), columns='W X Y Z'.split())
print(df) # prints the dataframe with random numbers
print(df['W']) # prints the column W
print(df[['W']]) # prints the column W as a dataframe