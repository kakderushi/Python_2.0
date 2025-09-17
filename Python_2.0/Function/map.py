'''
Map():
The map() Function is used to apply a given function to every item of an iterble such as list or tuple and 
returns a map object(which is iterator)

'''
s=['1','2','3','5']
res=map(int,s)
print(list(res))

'''
Parameter:
Function: The function we want to apply to every element of the iterable
iterable:The iterable whose elements we want to proceses

'''

fruits=['apple','banana','cherry']
res=map(str.upper, fruits)
print(list(res))
