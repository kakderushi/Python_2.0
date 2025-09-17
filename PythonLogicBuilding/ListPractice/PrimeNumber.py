# to this program check the if any number is prime or not


def isPrime(num):
    if num <=1:
        return False
    
    for i in range(2,int(num**0.5)+1):
        if num%i==0:
            return False
        
    return True
    
num=int(input())

if isPrime(num):
    print('yes')
else:
    print('No')