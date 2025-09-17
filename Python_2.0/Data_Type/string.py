'''
Python string is a sequence of characters python treats anything inside quotes a string 
'''

# creating string
s1 = 'GfG'
s2 = "GfG"
print(s1)
print(s2)

# accessing characters in python string 
# 1. Access using indexing 

s="GeeksforGeeks"

print(s[0])


# Accessing string with Negative Indexin: Python allows negative address reference to access characters from back of the string. eg: -1 refers to the last characters
s = "GeeksforGeeks"

# Accesses 3rd character: 'k'
print(s[-10])  

# Accesses 5th character from end: 'G'
print(s[-5]) 



# String slicing: is a way to extract portion of a string by specifying the start and end indexes.
s = "GeeksforGeeks"

# Retrieves characters from index 1 to 3: 'eek'
print(s[1:4])  

# Retrieves characters from beginning to index 2: 'Gee'
print(s[:3])   

# Retrieves characters from index 3 to the end: 'ksforGeeks'
print(s[3:])   

# Reverse a string
print(s[::-1])



# Strings Immutability 
# string characters are not deleted indivdually because of immutability
# we cannot update exiting string if we need then we create new strings





##### Python methods #######n 
