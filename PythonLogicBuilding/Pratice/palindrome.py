# Palindrome Check 
'''
Problem: Write a function to check if a given string is a palindrome (reads the same forward and backward).'''

def is_palindrome(s):
    #Ignore case and spaces
    s=s.lower().replace(" ","")
    return s== s[::-1]


#test cases
print(is_palindrome('radar'))
print(is_palindrome('Hello'))
