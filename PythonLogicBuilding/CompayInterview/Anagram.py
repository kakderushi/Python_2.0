
def anagram_string(str1,str2):
    
    if len(str1)!=len(str2):
        return False
    
    for i in range(len(str1)):
        for j in range(len(str2)):
            if str1[i]==str2[j]:
                return True
            
    return False
            
str1='listeny'
str2='silent'

output=anagram_string(str1,str2)
print(output)