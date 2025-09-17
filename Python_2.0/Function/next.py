# Python next() function returns the next item of an iterator 


l=[1,2,3,5]
l_iter=iter(l)
print(next(l_iter))
print(next(l_iter))
print(next(l_iter))


# Python next() : iterating a list using the next() function

# define a list
l = [1, 2, 3]  
# create list_iterator
l_iter = iter(l) 

while True:
    #item will be add 'end' if iteration is complete
    item=next(l_iter,'end')
    if item=='end':
        break
    print(item)