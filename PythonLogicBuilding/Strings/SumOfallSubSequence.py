#Given a number as integer s, find the sum of all the elements present in all possible subsequences of s.

def subsequenceSum(s):
    size=len(s)-1
    summ=0
    for i in s:
        summ+=int(i)*2**size
    return summ

Input='12356'
output=subsequenceSum(Input)
print(output)