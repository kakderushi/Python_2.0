''''Example: Input: arr = [3, 4, -7, 1, 3, 3, 1, -4] Target Sum: 0
Output: [3, 4, -7]'''


# taking input from aray

arr=list(map(int,input().split()))
targt=int(input())

def Sub_array_sum(arr,target):
    subarrays=[]
    
    for i in range(len(arr)):
        sum_so_far=0 #initalize sum for each new start
        for j in range(i,len(arr)):
            sum_so_far +=arr[j] # add current element to sum
            
            #if sum matches target, add subarray to result
            if sum_so_far==target:
                subarrays.append(arr[i:j+1])
                
    return subarrays

#driver code
print(Sub_array_sum(arr,targt))