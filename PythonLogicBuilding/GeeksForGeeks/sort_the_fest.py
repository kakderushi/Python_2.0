
def is_common(s,t):
    
    for i in s:
        if i in t:
            return "Change"
        else:
            return 'Behappy'
        
s=list(input().split())
t=list(input().split())
ans=is_common(s,t)
print(ans)