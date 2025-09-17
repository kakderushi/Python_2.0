
arr1=list(map(int,input().split()))
arr2=list(map(int,input().split()))

def median_sorted(arr1,arr2):
    # Merge and sort both arryas
    merged=sorted(arr1 + arr2)
    n=len(merged)
    
    # if length is odd , return middle element
    if n%2==1:
        return merged[n//2]
    
    #If length is even return average of two middle elements
    return (merged[n//2-1] + merged[n//2])/2

print(median_sorted(arr1,arr2))
    
    
        