# Once set is created we cannot change it's values but we can add or remove values


# ADD


# Add items inside the set
thisset = {"apple", "banana", "cherry"}
thisset.add('orange')
print(thisset)

# Add sets 

thisset = {"apple", "banana", "cherry"}
tropical = {"pineapple", "mango", "papaya"}

thisset.update(tropical)
print(thisset)


# Add any iterable 
# we can update any iterbale inside ths set

thisset = {"apple", "banana", "cherry"}
mylist=[1,2,3,4]

thisset.update(mylist)
print(thisset)



# REMOVE

# to remove an item in a set use the remove() or the discard() method
thisset = {"apple", "banana", "cherry"}

thisset.remove("banana")

print(thisset)
