'''
The memoryview() function in python is used to create a memory view object
that allows us to access and manipulate the internal data of an object
without copying it. This is particulary useful for handling large datasets efficiently beacause it avoids the overhead of copying data
'''

#creating a memory view of a bytearray
data=bytearray('Hello','utf-8')
mv=memoryview(data)
print(mv[4])
print(data)