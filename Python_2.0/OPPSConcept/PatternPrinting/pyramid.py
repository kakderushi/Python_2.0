# Function to print full pyramid pattern
def full_pyramid(n):
    for i in range(1, n + 1):
        # Print leading spaces
        for j in range(n - i):
            print(" ", end="")
        
        # Print asterisks for the current row
        for k in range(1, 2*i):
            print("*", end="")
        print()
        
    for i in range(n,1):
        for j in range(i):
            print(' ',end="")
        for k in range(n,2*i):
            
            print('*',end="")
        print()
   
full_pyramid(5)
