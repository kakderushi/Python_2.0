'''
n1=11
n2= 15

output: 4

The numbers 12, 13,14, 15 have no repeated digits while 11 does.


Apporach:
1) Iterate through each number in the range n1, n2
2) convert the number to a string and check if all its characters are unique using a set
3) count and return the numbers that satisfy this condition
'''
num1=int(input())
num2=int(input())

def no_repeated_digits(num1,num2):
    cnt=0
    for num in range(num1,num2+1):
        if len(str(num))==len(set(str(num))): # check if digits are unique
            cnt+=1
    return cnt

print(no_repeated_digits(num1,num2))
            
