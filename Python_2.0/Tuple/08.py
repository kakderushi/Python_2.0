# concecutive kth column difference in tuple list
'''
test_list=[(5, 4, 2), (1, 3, 4), (5, 7, 8), (7, 4, 3)] 
k = 2 
#using loop
res=[]

for i in range(len(test_list)-1):
    
    diff=test_list[i+1][k] -test_list[i][k]
    res.append(abs(diff))
    
print(res)

'''




# kth column product in tuple list
test_list = [(5, 6, 7), (1, 3, 5), (8, 9, 19)]
#output 655
k=2
res=1

for i in test_list:
    res*=i[k]
print(res)


# fattern tuple of list to tuple

from itertools import chain

tup = ([5, 6], [6, 7, 8, 9], [3])

res = tuple(chain.from_iterable(tup))
print(res)


# fattern tuples list to string
test_list = [('1', '4', '6'), ('5', '8'), ('2', '9'), ('1', '10')]
res=' '.join(idx for tup in test_list for idx in tup)
print(res)

