#filter range length of tuples

# Initializing list of tuples 
'''
 a= [(1, 2), (3, 4, 5), (6,), (7, 8, 9, 10)]  
min_len, max_len = 2, 3  

# Filtering tuples based on length  
res = [t for t in a if min_len <= len(t) <= max_len]  

print(res)
''' 




# Assign frequency to tuples
#Appraoach first store empty elements inside the res list
# then creater another list to ietarat thorugh it 
def assign_freq(test_list):
    res=[]
    for i in test_list:
        if i not in res:
            res.append(i)
    res1=[]
    for i in res:
        x=list(i)
        x.append(test_list.count(i))
        p=tuple(x)
        res1.append(p)
    return res1
        
test_list=[(6,5,8),(2,7),(6,5,8),(9,),(2,7)]
res=assign_freq(test_list)
print(res)
#output: [(6,5,8,2),(2,7,2),(9,1)]



# test if tuple is istinct provide me trust or false

test_list=(1,5,6,4)

res=True
temp=set()

for ele in test_list:
    if ele in temp:
        res=False
        break
    temp.add(ele)
print(res)







