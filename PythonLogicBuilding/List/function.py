# python add list items

# Append items

thislist = ["apple", "banana", "cherry"]
thislist.append("orange")
print(thislist)


# Extend List
# To append elements from another list to the current list use the extend() method
# The elements will be added to the end of the list
thisList=['apple','banana','cherry']
tropical=['mango','pinepalle']
thislist.extend(tropical)
print(thisList)


# Add any iterable

'''
The extend() method does not have to append list you can add any iterbale object tuple, sets, dictinaries

'''

thisList=['apple','cherry']
thisTuple=("kiwi",'orange')
thisList.extend(thisTuple)
print(thisList)


