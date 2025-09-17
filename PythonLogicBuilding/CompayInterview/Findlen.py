# find length without len()
def find_len(s):
    cnt=0
    for i in s:
        cnt+=1
        
    return cnt

input='data'
output=find_len(input)
print(output)