# Cross Pairing in tuple list

test_tuple1=[(1,7),(6,7),(8,100),(4,21)]
test_tuple2=[(1,3),(2,1),(9,7),(2,17)]

#output: [(7,3)]
# one occured as tuple element at pos 1 in both tuple its 2nd element are paired and returned
# brute force approch
result=[]
for i in range(len(test_tuple1)):
    t1=test_tuple1[i] # get the tuple from first list
    t2=test_tuple2[i]# get the tuple from second list
    
    if t1[0] ==t2[0]:
        result.append((t1[1],t2[1]))
print(result)
    
    
# second method
test_tuple1 = [(1, 7), (6, 7), (8, 100), (4, 21)]
test_tuple2 = [(1, 3), (2, 1), (9, 7), (2, 17)]

result = []

# Iterate through both tuples simultaneously
for t1, t2 in zip(test_tuple1, test_tuple2):
    # Check if the first element of both tuples is the same
    if t1[0] == t2[0]:  
        # Append the second elements as a tuple
        result.append((t1[1], t2[1]))

print(result)

    
#list comprehension
test_tuple1 = [(1, 7), (6, 7), (8, 100), (4, 21)]
test_tuple2 = [(1, 3), (2, 1), (9, 7), (2, 17)]

res=[(sub1[1],sub2[1]) for sub2 in test_tuple2 for sub1 in test_tuple1 if sub1[0]==sub2[0]]
print(res)

# using dictionary 

def cross_pairing(list1,list2):
    dict1={}
    for tup1 in list1:
        dict1[tup1[0]]==tup1[1]
    
    
    
    
list1 = [(1, 7), (6, 7), (9, 100), (4, 21)]
list2 = [(1, 3), (2, 1), (9, 7), (2, 17)]
mapped_tuples = cross_pairing(list1, list2)
print(mapped_tuples)