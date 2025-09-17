'''
A string is a sequence of characters.
Python treats anything inside quotes as a string. This includes letters, numbers, and symbols.
Python has no character data type so single character is a string of length 1.
'''
'''
Why Are Strings Immutable in Python?
In Python, strings are immutable, meaning once a string is created, it cannot be changed. Any modification creates a new string instead of modifying the original.

Reasons Why Strings Are Immutable
1. Memory Efficiency (String Interning)
Python reuses strings to save memory.

When you create multiple identical strings, Python may point them to the same memory location.
'''
s='GFG'
print(s[1]) # access the 2nd char
s1=s+s[0]
print(s1)


# Table of content

#1) Creating a String: strings can be created using eithe single or double quote

s1='gfg'
s2='sgg'

print(s1)
print(s2)

#2) Accessing characters in python string: strings in python are sequence of characters so we can access individal characters using indexing strings are indexed starting from o an d-1

s='geeksforgeeks'
print(s[0])
print(s[5])

# Access string with Negative indexing:it will access from back side or last characters eg. -1 refers to the last characters and -2 refers to the second last character and  so on.

s = "GeeksforGeeks"

# Accesses 3rd character: 'k'
print(s[-10])  

# Accesses 5th character from end: 'G'
print(s[-5]) 


#3) string slicing:

s='geeksforgeeks'
# 1 to 3 characters
print(s[1:4])

#at last 2 index
print(s[:3])

# starting from index 3
print(s[3:])



# 4 ) String Immutability:Strings in Python are immutable. This means that they cannot be changed after they are created. If we need to manipulate strings then we can use methods like concatenation, slicing, or formatting to create new strings based on the original.

s = "geeksforGeeks"

# Trying to change the first character raises an error
# s[0] = 'I'  # Uncommenting this line will cause a TypeError

# Instead, create a new string
s = "G" + s[1:]
print(s)


# 5) Deleting a string:In Python, it is not possible to delete individual characters from a string since strings are immutable. However, we can delete an entire string variable using the del keyword
s = "GfG"

# Deletes entire string
del s  

# Updating a string:To update a part of a string we need to create a new string since strings are immutable.


s='hello geeks'

s1='H' + s[1:]

s2=s.replace('geeks', 'geeksforgeeks')
print(s1)
print(s2)



# Common String methods:1) len() 2) upper() 3) lower() 4)strip() 5) replace() 


# concatenating and repeating strings:We can concatenate strings using + operator and repeat them using * operator.

s1='hello'
s2='word'
s3=s1 + " " +s2
print(s3)

s="hello"

print(s*4)




#5: Formating strings:Python provides several ways to include variables inside strings.

# using f strings

name='Alice'
age=22

print(f'name:{name}, age {age}')


# 6: Using in for string membership testing
# the in keyword checks if a particular substring is present in a string or not
s = "GeeksforGeeks"
print("Geeks" in s)
print("GfG" in s)
