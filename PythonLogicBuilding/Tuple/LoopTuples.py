
num=(1,23,45,6,7)

for x in num:
    print(x)
    

# Loop through the index Numbers

'''
you can also loop through the tuple items by referring to their index number.

Use the range() and len() functions to create a suitable iterable.
'''

num=(1,23,45,6,7)
for i in range(len(num)):
    print(num[i])
    
    
    
    
# using while loop
num=(1,23,45,6,7)
i=0
while i < len(num):
    print(num[i])
    i=i+1
