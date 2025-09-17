'''
Python tuple is collection of objects separated by commos A tuple is similiar list of terms
pf indexing nestead objects andd repetition but the main differnce between both is pythoon tuple is immutable unlike the python list which is mutable


'''

t=(10,20,30)
print(t)
print(type(t))

# what is immutable in tuples:

'''
1) Like lists tuples are orderd and we can access their elements using their index values
2)we cannot update items to a tuple once it is created
3)tuples cannot be appended or extended
4)we cannot remove items from a tuple once it is created.
'''

t=(1,2,3,4,5)
#tuples are indexed
print(t[1])
print(t[4])

# tuples can contain duplicates elements
t=(1,2,3,2,1,3,3)
print(t)

# if tyring to update my tuples elemets it will gives me an error
#t[4]=100
print(t)
'''
TypeError: 'tuple' object does not support item assignment
'''
# traverse through a tuple using loop
t=(1,22,3,4,6,7)

for x in t:
    print(x,end=" ")


# concatenation if tuples
t1=(0,1,2,3)
t2=('python','geek')

print(t1+t2) 

#Repetition of python tuples:
t=('python')*3
print(t)

#silcing tuples in python

# code to test slicing
t = (0 ,1, 2, 3)

print(t[1:])
print(t[::-1])
print(t[2:4])

#Deletion of tuple
'''
Note: Remove individual tuple elements is not possible, but we can delete the whole Tuple using Del keyword.
'''
# Code for deleting a tuple
t = ( 0, 1)

del t
print(t)




'''
tuples operation:
1) concatenation
2)Repetition
3)membership testing
4)slicing 
5)length


methods of tuples
count(value)
Returns the number of times a specified value appears in the tuple.

'''

t = (1, 2, 3, 1, 4)
print(t.count(1))  # Output: 2


# index:index(value[, start[, end]]):
'''
Returns the index of the first occurrence of a specified value. Raises a ValueError if the value is not found.
You can also specify optional start and end parameters to limit the search.
'''

t = (1, 2, 3, 1, 4)
print(t.index(1))  # Output: 0
print(t.index(1, 1))  # Output: 3


# membership 

t=(1,2,3)
print(2 in t)

#silcing 
t = (1, 2, 3, 4, 5)
print(t[1:4])  # Output: (2, 3, 4)