
# Find words which are greater than given length of k
'''
Input : str = "hello geeks for geeks 
          is computer science portal" 
        k = 4
Output : hello geeks geeks computer 
         science portal
Explanation : The output is list of all 
words that are of length more than k.
'''

st='hello geeks for geeks is computer science portal'
k=4
s=st.split()

result=[]
for i in s:
    if len(i) >k:
        result.append(i)
        
print(result)




# Removing ith character from a string
s='pythonprogramming'
i=6

result=s[:i] + s[i+1:]
print(result)

# split and join string

a='hello, how are you'
words=a.split()
b='_'.join(words)
print(b)