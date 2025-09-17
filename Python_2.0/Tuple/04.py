#input
tuple1=(7,2)
tuple2=(7,8)

res=[]

for i in tuple1:
    for j in tuple2:
        res.append((i,j))
        res.append((j,i))

print(res)



# remove tuples of length k:
def remove_len_k(tuple1,k):
    result=[]
    
    for i in range(len(tuple1)):
        if len(tuple1[i])!=k:
            result.append(tuple1[i])
    return result
            


k=2
tuple1=[(4,5),(4,),(8,6,7),(1,),(3,4,6,7)]
res=remove_len_k(tuple1,k)
print(res)



# Remove tuples from the list having every elements as None
def remove_none(test_list):
    result=[]
    for tup in test_list:
        res=[]
        for item in tup:
            if item is not None:
                res.append(item) 
        if len(res)>0:
            result.append(tuple(res))
    return result 

test_list=[(None,2),(None,None),(3,4),(12,3),(None,)]
res=remove_none(test_list)
print(res)


# elements frequency in tuple
test_tup=(4,5,4,5,6,6,5)
res={}
y=[]
x=list(test_tup)
for i in x:
    if i not in y:
        y.append(i)
    for i in y:
        res[i]=x.count(i)
print(res)
        
    


        
        