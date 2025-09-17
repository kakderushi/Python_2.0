


#orginal list
mylist=[1,2,3,4,5]

for i in range(len(mylist)):
    if mylist[i]%2 ==0:
        mylist[i]=mylist[i]**2
    else:
        mylist[i]=mylist[i]**3
        
        
print(mylist)
    