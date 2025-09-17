# count occurences of each character in the string

def character_occur(s):
    # create a dictionary for char counts
    char_count={}
    # iterate through each character in the string
    for char in s:
        if char not in char_count:
            char_count[char]=1
        else:
            char_count[char]+=1
             
    return char_count
           

Input='apple'
output=character_occur(Input)

print(output)