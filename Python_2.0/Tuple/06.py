# find tuples which have all elements divisible by k from a lisst of tuples
'''
Appraoch:
create empty list to store output of program
then used is_valid boolean expression to check element is divissible by k or not 
if element is not False then it goes to this empty list
'''
def divisible_by_k(tess_list,K):
    result=[]
    
    for tup in tess_list:
        is_valid=True
        for num in tup:
            if num%K!=0:
                is_valid=False
                break
            
        if is_valid:
            result.append(tup)
            
    return result
        
tess_list=[(6, 24, 12), (60, 12, 6), (12, 18, 21)]
K = 6
res=divisible_by_k(tess_list,K)
print(res)


# program to find tuples with positive elements in list of tuples
def find_tuples(test_list):
    res=[]
    
    for i in test_list:
        is_valid=True
        for j in i:
            if j<0:
                is_valid=False
                break
        if is_valid:
            res.append(i)
    return res
                
            

test_list = [(4, 5, 9), (-3, 2, 3), (-3, 5, 6), (4, -6)] 
res=find_tuples(test_list)
print(res)
#Output : [(4, 5, 9)] 


# count tuples occurrence in list of tuples

Input=[[('hi','bye')],[('geeks','forgeeks')],[('a','b')],[('hi','bye'),('a','b')]]

check_ele=('a','b')
x=[i for i in  Input if i==check_ele]
print(len(x))


# Removing duplicates from tuples
'''
1) create empty set
2)then use tuple and set
'''
test_tup=(1,3,5,2,3,5,1,1,3)

res=tuple(set(test_tup))
print(res)


#2 using in and not in operator
test_tup=(1,3,5,2,3,5,1,1,3)

res=[]

for i in test_tup:
    if i not in res:
        res.append(i)
    
print(tuple(res))



# Remove duplicates list in tuples

test_tup=([4,7,8],[1,2,3],[4,7,8],[9,10,11],[1,2,3])
# output: [[4,7,8],[1,2,3],[9,10,11]]


res=[]
for sublist in test_tup:
    if sublist not in res:
        res.append(sublist)
        
print(res)
   
#Extract digits from tuple list

test_list=[(15,3),(3,9)]
#output: [9,5,3,1]

temp=""
for i in tess_list:
    for j in i:
        temp+=str(i)
res=list(map(int,set(x)))


#2) using list comprehension 
# Initializing list
test_list = [(15, 3), (3, 9), (1, 10), (99, 2)]

temp="".join([str(i) for sublist in test_list for i in sublist])
result=set(temp)

result=[int(i) for i in result]
print(str(list(result)))


