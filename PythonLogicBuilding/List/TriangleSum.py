MOD=10**9+7
def construct_triangle(arr):
    #start with the given array as the last row
    triangle=[arr]
    #repeat until we reach the top of row
    while len(triangle[0]) >1:
        new_row=[]
        for i in range(len(triangle[0])-1):
            new_value=(triangle[0][i] + triangle [0] [i+1])%MOD
            new_row.append(new_value)
            #insert at the top
        triangle.insert(0,new_row)
        
    result=[]
    for row in triangle:
        result.extend(row)
        return result
            

# Example usage
arr1 = [4, 7, 3, 6, 7]
arr2 = [1, 2, 4]

print(construct_triangle(arr1))  # Expected Output: [81, 40, 41, 21, 19, 22, 11, 10, 9, 13, 4, 7, 3, 6, 7]
print(construct_triangle(arr2))  # Expected Output: [9, 3, 6, 1, 2, 4]