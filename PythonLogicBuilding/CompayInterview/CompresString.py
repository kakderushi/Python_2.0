

def compres_string(s):
    compressed=''
    count=1
    
    for i in range(1,len(s)):
        if s[i]==s[i-1]:
            count+=1
        else:
            compressed+=str(count)+s[i-1]
            count=1
        
        
    #Add the last group 
    compressed+=str(count)+s[-1]
    
    return compressed


input_str='aaaabbbccd'   #output should be =4a3b2c1d
output_str=compres_string(input_str)
print(output_str)



