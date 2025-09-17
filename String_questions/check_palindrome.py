# check the palindrome or not
name= "A man is a panma"
temp_res=name.lower()
res=''

for i in temp_res:
    res=i+temp_res

if res==temp_res:
    print('palindrome ')
else:
    print('not palindrome')    