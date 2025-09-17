'''
A python dictionary is a data structure that stores the value in key:value pairs
values in dictionary can be of any data type and can be duplicated, whearas keys can't be repeated and must inmutable

'''
d = {1: 'Geeks', 2: 'For', 3: 'Geeks'}
print(d)

# Accessing dictionary items
# we can access a value from a dictionary by using the key within square brackets or get() method

d = { "name": "Alice", 1: "Python", (1, 2): [1,2,4] }
# accessing using key
print(d['name'])

# using get function
print(d.get('name'))


# adding and updation dictionary items

d={1:'geeks',2:'for',3:'geeks'}

d['age']=22

d[1]='python'
print(d)


# removing dictionary items
'''
del: removes an item by key
pop(): removes an item by key and returns its value
clear(): empties the dictionay
popitem(): removes and returns the last key-value pair
'''
d = {1: 'Geeks', 2: 'For', 3: 'Geeks', 'age':22}
# using del keyword
del d['age']
print(d)

#using pop() to remove an item and return the value

val=d.pop(1)
print(val)

# using pop item to removes and returns 
# the last key value pair

key, val=d.popitem()
print(key,val)



# iterate through a dictionary
# we can iterate over keys( using keys() method) values[using values()]
d = {1: 'Geeks', 2: 'For', 3: 'Geeks', 'age':22}

# iterate over keys
for key in d:
    print(key)
    
# iterate over values
for value in d.values():
    print(value)

#Iterate  over key-value pairs

for key , val in d.items():
    print(f'{key}:{value}')
    
    



      