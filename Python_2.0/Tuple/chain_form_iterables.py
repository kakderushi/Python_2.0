'''

iterbles.chain.from.iterble() is functionn form python 
itertools module it is used fo flatten an iterable of iterbles


'''
from itertools import chain

test_list=[[15,3],[3,9]]
flattend=list(chain.from_iterable(test_list))
print(flattend)
#output: [15,3,3,9]


