


user_dict={}

n=int(input("How many key value pairs do you want to add"))

# use a for loop to take inputs

for i in range(n):
    key=input(f"Enter key {i+1}:")
    value=input(f"Enter value for '{key}':")
    user_dict[key]=value
    
    
# print the final dictionay
print(user_dict)
    