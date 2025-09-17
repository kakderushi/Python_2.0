
from collections import Counter

def find_anagram_indices(s,p):
    if len(p) > len(s):
        return []  # Edge case
    
    p_count=Counter(p)  # Fequency count of p
    s_count=Counter(s[:len(p)]) # First window in s
    
    result=[]
    if s_count ==p_count:
        result.append(0)
        
    for i in range(len(p), len(s)):
        start_idx=i-len(p)  # The outgoing character
        # add the new character to the window
        s_count[s[i]]+=1
        
        #Remove the character going out of the window
        s_count[s[start_idx]]-=1
        if s_count[s[start_idx]]==0:
            del s_count[s[start_idx]]
            
        # compare maps
        if s_count == p_count:
            result.append(start_idx+1)
    return result


s= "cbaebabacd"
p = "abc"
print(find_anagram_indices(s, p))  # Output: [0, 6]