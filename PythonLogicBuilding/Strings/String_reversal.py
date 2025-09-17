

def reverse_string(s):
    res=''
    n=len(s)
    for i in range(n-1,-1,-1):
        if s[i] not in res and s[i]!=" ":
            res+=s[i]
            
    return res

s=input().strip()
output=reverse_string(s)
print(s)