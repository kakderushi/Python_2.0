
n=5
alpha=65
for row in range(0,n):
    for space in range(n-row):
        print(" ",end="")
        
    for j in range(0,row+1):
        print(chr(alpha),end=" ")
        alpha+=1
    alpha=65
    print()
        