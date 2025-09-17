'''
Example 1: Input:
"ThisIsAnAutomationEra
" Output:
"this is an automation era
"
Example 2: Input:
"HeyYou
" Output:
"hey you
" Explanation: For both examples,
spaces are inserted between each word, and all uppercase letters are converted to
lowercase
'''
# Take input from the user
name=input()
def camel_case(name):
    result=[]
    for i, char in enumerate(name):
        # Add space before uppercase letterss (except the first letter)
       if char.isupper() and i>0:
           result.append(" ")
       result.append(char.lower())
       
    return "".join(result)

#Printin the formatted result
print(camel_case(name))
    
    
    
    
    
camel_case(name)





