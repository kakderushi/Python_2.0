
a=[1,2,3,4,5]

for i in a:
    res=[(i,i*3)]
    print(res)
    
    
# multipy adjacent elements in tuple

test_tup=(1,2,3,49)

res=[]
for i in range(len(test_tup)-1):
    res.append(test_tup[i]*test_tup[i+1])
    
# convert into tuple
res=tuple(res)
print(res)


# join tuples if similar initial element

Input=[(5,6),(5,7),(5,8),(6,10),(7,13)]
#output [(5,6,7,8),(7,13)]
res=[]
for sub in Input:
    if res and res[-1][0]==sub[0]:
        res[-1].extend(sub[1:])
    else:
        for ele in sub:
            res.append(ele)
res=list(map(tuple,res))
print(res)
    
