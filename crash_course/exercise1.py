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


def domainGet(email):
    return email.split('@')[1]

print(domainGet('user@domain.com')) # prints 'domain.com'


def findDog(st):
    for word in st.split():
        if word.lower() == 'dog':
            return True
    return False

print(findDog('Is there a dog here?')) # prints True

def findDog(st):
    return 'dog' in st.lower().split()  
print(findDog('Is there a dog here?')) # prints True

def countDog(st):
    count = 0
    for word in st.lower().split():
        if word == 'dog':
            count += 1
    return count

print(countDog('This dog runs faster than the other dog.')) # prints 2

seq = ['soup','dog','salad','cat','great']
print(list(filter(lambda word: word[0] == 's', seq))) # prints ['soup', 'salad']

def caught_speeding(speed, is_birthday):
    if speed <= 60 or (is_birthday and speed <= 65):
        return 'No Ticket'
    elif speed <=80 or (is_birthday and speed <= 85):
        return 'Small Ticket'
    else:
        return 'Big Ticket'

print(caught_speeding(81, True)) # prints 'Small Ticket'   


def caught_speeding(speed, is_birthday):
    if is_birthday:
        speeding = speed - 5
    else:
        speeding = speed

    if speeding > 80:
        return 'Big Ticket'
    elif speeding > 60:
        return 'Small Ticket'   
    else:
        return 'No Ticket'

print(caught_speeding(81, True)) # prints 'Small Ticket'    



# lst = [1,2,3,4,5,6,7,8,9,10]

# boll_list = lst > 5 #TypeError: '>' not supported between instances of 'list' and 'int'
# print(boll_list) # prints [False False False False False  True  True  True  True  True]