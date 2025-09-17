
user_list=[]

n=int(input("How many elemnets do you want add to the list"))

for i in range(n):
    ele=input(f"Enter elements {i+1}:")
    user_list.append(ele)
    
print(user_list)

