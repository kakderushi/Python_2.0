# list are used to store multiple items in a single varibles
# list items are ordered, changeable and allow duplicates values.
# list length len()

myList=[2,4,5,6,7,8,9]
print(len(myList))
print(type(myList))

# The list() constructor : it is also possible to use the list() constructor when creating a new list

thisList=list((1,2,3,4,5))
print(thisList)

# access list itemss

print(thisList[1:5])


# change list items

thisList[3]='rushieksh'
print(thisList)

#insertion of list items
# the insert() method inserts an item at the specified index
thisList.insert(2,'rohit')
print(thisList)