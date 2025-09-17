# compress the string based on consecutive character counts

def string_compression(s):
    cnt=1
    compress=''
    
    for i in range(1,len(s)):
        if s[i]==s[i-1]:
            cnt+=1
        else:
            compress+=str(cnt )+ s[i-1]
            cnt=1
    # add the last elements
    
    compress+=str(cnt) + s[-1]
    
    return compress

Input='aaabbc'
output=string_compression(Input)
print(output)