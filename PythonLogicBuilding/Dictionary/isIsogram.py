
def isIsogram(s):
    # here we need to know frequencey of elements aslso wants to remove duplicates elements form the string so better appoarch should be taken as dictionay
    
    # create an empty to dictionaries to keep track of the elements
    char_map={}
    
    for char in s:
        #in dict keys are not taken as duplicates so i use this apprach
        if char in char_map:
            return 0
        else:
            char_map[char]=1
    return 1

s=input()
output=isIsogram(s)
print(output)

