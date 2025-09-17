
def good_string(s):
    
    if len(s)==1:
        return 'YES'
    
    for i in range(1,len(s)):
        distance=abs(ord(s[i])-ord(s[i-1]))
        cyclic_distance=min(distance,26-distance)
        
        if cyclic_distance!=1:
            return "NO"
        
    return "YES"
# take user input
s=input()
ans=good_string(s)
print(ans)