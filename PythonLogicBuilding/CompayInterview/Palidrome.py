

def isPalindrome(s):
    n=len(s)
    for i in range(0,n-1):
        if s[i]==s[n-1]:
            return True
        
        return False
Input='radark'
output=isPalindrome(Input)
print(output)