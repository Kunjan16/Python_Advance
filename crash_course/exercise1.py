x = 7 ** 4
print(x) # prints 2401

s = "Hi there Sam!"
print(s.split()) # prints ['Hi', 'there', 'Sam!']

planet = "Earth"
diameter = 12742
print('The diameter of {} is {} kilometers.'.format(planet, diameter)) # prints 'The diameter of Earth is 12742 kilometers.'

lst = [1,2, [3,4],[5, [100,200,['hello']],23,11],1,7]
print(lst[3][1][2]) # prints 'hello'
print(lst[3][1][2][0]) # prints hello

d = {'k1': [1,2,3, {'tricky': ['oh', 'man', 'inception', {'target': [1,2,3,'hello']}]}]}
print(d['k1'][3]['tricky'][3]['target'][3]) # prints 'hello'