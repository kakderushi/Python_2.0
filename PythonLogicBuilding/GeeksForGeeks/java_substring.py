def javaSub(s,l,r):
    return s[l:r+1]
    
    
s=input()
l,r=input().split()
l=int(l)
r=int(r)
res=javaSub(s,l,r)
print(res)