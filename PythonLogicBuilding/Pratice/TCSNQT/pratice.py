mylist=[1,4,2,7,9,12]

#Iterate through the list and modify values
for i in range(len(mylist)):
    if mylist[i]%2==0:
        mylist[i]=mylist[i]**2
    else:
        mylist[i]=mylist[i]**3

print(mylist)