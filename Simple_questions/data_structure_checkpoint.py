import math


s = 'hello'
print(s[1]) # prints 'e'
print(s[::-1]) # prints 'olleh'
print(s[:]) # prints 'hello'
print(s[4]) # prints 'o'
print(s[-1]) # prints 'o'

#square root

print(math.sqrt(16)) # prints 4.0
print(math.hypot(3, 4)) # prints 5.0

list = [0, 0, 0]
value = (0, 0, 0)
new_list = list(value)
print(new_list) # prints [0, 0, 0]

list1 = [1, 2,[3, 4, "hello" ]]
list1[2][2] = "goodbye"
print(list1) # prints [1, 2, [3, 4, 'goodbye']]

list2 = [5, 3, 4, 6, 1]
list2.sort()
print(list2) # prints [1, 3, 4, 5, 6]
sorted_list = sorted(list2)
print(sorted_list) # prints [1, 3, 4, 5, 6]

d = {'simple_key': 'hello'}
print(d['simple_key']) # prints 'hello'

d = {'k1': {'k2': 'hello'}}
print(d['k1']['k2']) # prints 'hello'

d = {'k1': [{'nest_key': ['this is deep', ['hello']]}]}
# y = d['k1']
# print(y) # prints [{'nest_key': ['this is deep', ['hello']]}]
# z = y[0]
# print(z) # prints {'nest_key': ['this is deep', ['hello']]}
# w = z['nest_key']
# print(w) # prints ['this is deep', ['hello']]
# print(w[1]) # prints ['hello']
# print(w[1][0]) # prints 'hello'
print(d['k1'][0]['nest_key'][1][0]) # prints 'hello'
d = {'k1': [1, 2, {'k2': ['this is tricky', {'tough': [1, 2, ['hello']]}]}]}
print(d['k1'][2]['k2'][1]['tough'][2][0]) # prints 'hello'

#we cannot sort a dictionary as it is unordered collection of items. However we can sort the keys of a dictionary and get the values in sorted order.

list3 = [1, 2, 3, 4, 4, 5, 5]
print(set(list3)) # prints {1, 2, 3, 4, 5} - removes duplicates and returns a set




#for loop
seq = [1, 2, 3, 4, 5]
for item in seq:
    print(item) # prints 1 2 3 4 5

for num in seq:
    print(num) # prints 1 2 3 4 5

for num in seq:
    print('hello') # prints 'hello' 5 times


#while loop
i = 1
while i < 5:
    print('i is: {}'.format(i)) # prints 'i is: 1' 'i is: 2' 'i is: 3' 'i is: 4'
    i += 1

#range function
for x in seq:
    print(x) # prints 1 2 3 4 5

for x in range(5):
    print(x) # prints 0 1 2 3 4

list = []
for x in(range(0, 5)):
    list.append(x)
print(list) # prints [0, 1, 2, 3, 4]


x = [1, 2, 3, 4]

out = []
for num in x:
    out.append(num**2)
print(out) # prints [1, 4, 9, 16]

out = [num**2 for num in x] #list comprehension
print(out) # prints [1, 4, 9, 16]

def my_func(param1='default'):
    """
    This is a docstring.
    It explains what the function does.
    """
    print(param1)   
my_func('new param') # prints 'new param'

def my_name(name):
    print('Hello, ' + name)
my_name('Kunjan') # prints 'Hello, Kunjan'

def square(num):
    return num**2
print(square(3)) # prints 9

#map
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(square, numbers))
print(squared_numbers) # prints [1, 4, 9, 16, 25]

def times2(var):
    return var*2
print(times2(numbers[0])) # prints 2
print(list(map(times2, numbers))) # prints [2, 4, 6, 8, 10]

#lambda expressions
t = lambda var: var*2
print(t(6)) # prints 12
print(list(map(lambda num: num*3, numbers))) # prints [3, 6, 9, 12, 15]

#filter
filtered_numbers = list(filter(lambda num: num%2 == 0, numbers))
print(filtered_numbers) # prints [2, 4]


#methods
my_string = "Hello, World!"
print(my_string.upper()) # prints "HELLO, WORLD!"
print(my_string.lower()) # prints "hello, world!"
print(my_string.split(',')) # prints ['Hello', ' World!']

#dictionaries
d = {'k1': 1, 'k2': 2}  
d['k1'] # prints 1
d.copy() # prints {'k1': 1, 'k2': 2}    
d.keys() # prints dict_keys(['k1', 'k2'])
d.values() # prints dict_values([1, 2])
d.items() # prints dict_items([('k1', 1), ('k2', 2)])

#Tuple Unpacking
my_list = [(1, 2), (3, 4), (5, 6)]
for a, b in my_list:
    print(a) # prints 1 3 5
    print(b) # prints 2 4 6


