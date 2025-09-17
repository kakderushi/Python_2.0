

def concate_words(str1,str2):
    result=''
    
    # iterate through both strings using their indices
    max_len=max(len(str1),len(str2))
    
    for i in range(max_len):
        if i < len(str1):
            result+=str1[i]+" "
        if i <len(str2):
            result+=str2[i]+" "
            
    return result


str1="Rushikesh"
str2='kakde'    
# RK ua sk hd ie k s h
output=concate_words(str1,str2)
print(output)