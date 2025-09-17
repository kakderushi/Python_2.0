# change tuple values

'''
Once a tuple is created, you cannot change its values. Tuples are unchangeable, or immutable as it also is called.

But there is a workaround. You can convert the tuple into a list, change the list, and convert the list back into a tuple.
'''
# tuple
x=(1,2,3,4,5)
y=list(x)
y[2]=456
x=tuple(y)
print(x)


# Add items 

'''
Since tuples are immutable they do not have a built in append() method, but there are other ways to add items to tuple
convert it into list then add new items then again convert it into list
'''
n1=(1,23,45,6,7)
n2=list(n1)
n2.append('orange')
n1=tuple(n2)
print(n1)

# remove items
'''
Tuples are unchangeable, so you cannot remove items from it, but you can use the same workaround as we used for changing and adding tuple items:
'''
thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.remove("apple")
thistuple = tuple(y)
print(thistuple)