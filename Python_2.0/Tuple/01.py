k=2
test_tup=(1,22,3,4,5)
test_tup=list(test_tup)
temp=sorted(test_tup)
res=tuple(temp[:k]+temp[-k:])
print(res)