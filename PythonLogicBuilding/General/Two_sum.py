def two_sum(my_list,target):
    result=[]
    
    for i in range(0,len(my_list)):
        for j in range(i+1,len(my_list)):
            if my_list[i] + mylist[j] ==target:
                result=[i,j]
                
    return result
    
mylist=[2,7,11,15]
target=9

res=two_sum(mylist,target)
print(res)