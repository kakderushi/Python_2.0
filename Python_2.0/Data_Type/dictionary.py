'''
A python dictionary is data structure that stores the value in key value pairs
Values in a dictionary can be of any data type and can be duplicated
key can't be repeated and must be immutable

'''
d = {1: 'Geeks', 2: 'For', 3: 'Geeks'}
print(d)

#Accessing Dictionary items
d = { "name": "Alice", 1: "Python", (1, 2): [1,2,4] }
# access using key
print(d['name'])

# acceses using get()
print(d.get('name'))



#Adding and updating dictionary items
d = {1: 'Geeks', 2: 'For', 3: 'Geeks'}
# Adding a new key-value pair
d["age"] = 22
# Updating an existing value
d[1] = "Python dict"
print(d)


# Removing dictionay items
d = {1: 'Geeks', 2: 'For', 3: 'Geeks', 'age':22}

# Using del to remove an item
del d["age"]
print(d)
# Using pop() to remove an item and return the value
val = d.pop(1)
print(val)
# Using popitem to removes and returns
# the last key-value pair.
key, val = d.popitem()
print(f"Key: {key}, Value: {val}")
# Clear all items from the dictionary
d.clear()
print(d)




#Iterating Through a dictionary: we can iterate over keys using keys() method , values usin values() method()

d = {1: 'Geeks', 2: 'For', 'age':22}

#Iterate over keys
for key in d:
    print(key)
    
# Iterate over values
for value in d.values():
    print(value)
    
# iterate through over key value
for key , value in d.items():
    print(f"{key}:{value}")
