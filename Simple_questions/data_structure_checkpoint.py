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

