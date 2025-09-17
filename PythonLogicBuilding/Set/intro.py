'''
Sets are used to store multiple items in single varible

A set is collection which is unorderd , unchegable* , and indexed


Note: sets items are unchengeble but you can remove items and add new items

'''

thisset={'apple','orange','mango'}
print(thisset)



# Duplicates values will be ingorned by the set

thisset={'apple','orange','mango','mango','mango'}
print(thisset)


# note the values True and 1 are considered the same values in sets, and treated as duplicates
thisset = {"apple", "banana", "cherry", True, 1, 2}

print(thisset)

# Note: The values False and 0 are considered the same value in sets and are treated as duplicates
thisset = {"apple", "banana", "cherry", False, True, 0}

print(thisset)