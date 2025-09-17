#First Non repeating character


def first_non_repeating(s):
    res=""
    
    for i in range(1,len(s)):
        if s[i]!=s[i-1]:
            res=s[i]
            break     
    return res         
input='swiss'
output=first_non_repeating(input)
print(output)