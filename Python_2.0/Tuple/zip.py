'''
The zip() function in Python is used to pair elements from multiple iterables (like lists or tuples) together into tuples. It allows you to iterate over multiple sequences simultaneously.


'''
list1 = [1, 2, 3]
list2 = ['a', 'b', 'c']

zipped = zip(list1, list2)
print(list(zipped))
