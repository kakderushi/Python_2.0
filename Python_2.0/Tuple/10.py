# python program to convert tuple into list by adding the given string after every element
'''
test_tup=(5,6,7)
k='GFG'
#output [5,'GFG',6,'GFG',7,'GFG']

res=[ele for sub in test_tup for ele in (sub,k)]
print(res)


# python convert tuple to tuple pair

test_tuple=('A','B','C')
#output: 


# Extract tuples having k digit elements
test_list=[(54,2),(34,55),(222,23),(12,45),(78,)]
k=2

res=[]
for tup in test_list:
    flag=True
    for ele in tup:
        if len(str(ele))!=k:
            flag=False
            break
        
    if flag:
        res.append(tup)
print(res)


#Extract symmetric tuples 
'''
'''
Input : test_list = [(6, 7), (2, 3), (7, 6)] 
Output : {(6, 7)} 
'''
test_list=[(6,7),(2,3),(7,6)]
temp_set=set()
res=[]
for tpl in test_list:
    if tpl in temp_set or (tpl[1],tpl[0]) in temp_set:
        res.append(tpl)
    else:
        temp_set.add(tpl)
    
print(res)



# Python program to sort tuples by their maximum element

tst_list=[(4,5,5,7),(1,3,7,4),(19,4,5,3),(1,2)]
#output: {(19,4,5,3),(4,5,5,7),(1,2,7,4),(1,2)}

