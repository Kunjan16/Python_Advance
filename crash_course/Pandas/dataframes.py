import numpy as np
import pandas as pd

from numpy.random import randn
np.random.seed(101) #we can set the seed to get the same random numbers every time we run the code
df = pd.DataFrame(randn(5, 4), index='A B C D E'.split(), columns='W X Y Z'.split())
print(df) # prints the dataframe with random numbers
print(df['W']) # prints the column W
print(df[['W']]) # prints the column W as a dataframe
print(df[['W', 'Z']]) # prints the columns W and Z
df['new'] = df['W'] + df['Y']
print(df)
df.drop('new', axis=1, inplace=True) # drops the column new
print(df)
df.drop('E', axis=0, inplace=True) # drops the row E
print(df)

print(df.shape) # prints the shape of the dataframe

print(df.loc['A']) # prints the row A
print(df.iloc[2]) # prints the third row (index 2)

print(df.loc['B', 'Y']) # prints -0.8480769834036315
print(df.loc[['A', 'B'], ['W', 'Y']])

print(df > 0) # returns a dataframe of boolean values where the condition is met
booldf = df > 0
print(df[booldf]) # prints the dataframe where the condition is met
print(df[df['W'] > 0]) # prints the dataframe where the column W is greater than 0
print(df[df['Z'] < 0]) # prints the dataframe where the column Z is less than 0
print(df[df['W'] > 0][['Y', 'Z']]) # prints the dataframe where the column W is greater than 0 and only the columns Y and Z

print(df[(df['W'] > 0) & (df['Y'] > 1)]) # prints the dataframe where the column W is greater than 0 and the column Y is greater than 1
print(df[(df['W'] > 0) | (df['Y'] > 1)]) # prints the dataframe where the column W is greater than 0 or the column Y is greater than 1
newdf = df.reset_index() # resets the index of the dataframe
print(newdf)
print(newdf.set_index('index')) # sets the index of the dataframe to the column index
print(newdf.set_index('index', inplace=True)) # sets the index of the dataframe to the column index and modifies the dataframe in place
newindex = 'CA NY WY OR'.split()
df['States'] = newindex # adds a new column States to the dataframe
print(df)