# remove duplicates from a string

def remove_duplicates(s):
    res=[]
    
    
    for i in range(len(s)):
        if s[i] not in res:
            res.append(s[i])
            
    return res
    
Input='programming'
output=remove_duplicates(Input)

print(output)