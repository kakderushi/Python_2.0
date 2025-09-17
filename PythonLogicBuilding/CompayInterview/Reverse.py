
def reverse_str(s):
    res=''
    n=len(s)
    for i in range(n-1,-1,-1):
        res=res+s[i]
        
    return res

Input='hello'
output=reverse_str(Input)
print(output)