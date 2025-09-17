# python program to sort a list of tuples alphabetically

'''
1) iterate through loop
2)check character is greater or less than equal

'''
def SortTuple(tup):
     
    # Getting the length of list 
    # of tuples
    n = len(tup)
     
    for i in range(n):
        for j in range(n-i-1):
             
            if tup[j][0] > tup[j + 1][0]:
                tup[j], tup[j + 1] = tup[j + 1], tup[j]
                 
    return tup
     
# Driver's code
 
tup = [("Amana", 28), ("Zenat", 30), ("Abhishek", 29),
        ("Nikhil", 21), ("B", "C")]
         
print(SortTuple(tup))


# Combinations of sum with tuples in tuple list
test_list=[(2,4),(6,7),(5,1),(6,10)]


'''
# [(8, 11), (7, 5), (8, 14), (11, 8), (12, 17), (11, 11)]

2+6,4+7=(8,11)
2+5, 4+1= (7,5)
2+6, 2+10 =(8,14)
6+5, 7+1=(11,8)
6+6 , 7+10=(12,17)
5+6, 1+10 =(11,11)

Approach:
create an empty list to store result of program

'''
result=[]
for i in range(len(test_list)):
    for j in range(i+1,len(test_list)):
        result.append((test_list[i][0] + test_list[j][0],
                       test_list[i][1] + test_list[j][1]))
print(result)
     

# custom sorting in list of tuples

test_list = [(7, 8), (5, 6), (7, 5), (10, 4), (10, 1)]

# Implementing bubble sort manually
n = len(test_list)

for i in range(n):
    for j in range(0, n - i - 1):
        # Sort by the first value in descending order
        # If first values are the same, sort by second value in ascending order
        if (test_list[j][0] < test_list[j + 1][0]) or (
            test_list[j][0] == test_list[j + 1][0] and test_list[j][1] > test_list[j + 1][1]
        ):
            test_list[j], test_list[j + 1] = test_list[j + 1], test_list[j]

print(test_list)

 
