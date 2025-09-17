
def missing_elements(my_list):
    n=len(my_list)+1
    total_sum=n*(n+1)//2
    original_sum=0
    for item in range(0,n-1):
        original_sum=original_sum + my_list[item]
        
    res=total_sum-original_sum
    return res

# taking a list of integers as input
my_list=list(map(int,input().split()))
res=missing_elements(my_list)
print(res)

