'''
input:
str = "geeks"

Output:
....g
...ge
..gee
.geek
geeks

'''


def triangle_downwards(s):
    for i in range(len(s)-1,-1,-1):
        s1=i * '.'
        s1+=s[0:len(s)-i]
        print(s1)

S=input()
res=triangle_downwards(S)
print(res)