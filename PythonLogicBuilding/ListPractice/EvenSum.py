'''
Write a function to remove all duplicates from a list while maintaining the order of elements.
Example: Input: [4, 5, 4, 2, 1, 5], Output: [4, 5, 2, 1]
'''
def removeDuplicates(inputList):
    result=[]
    
    for item in inputList:
        if item not in result:
            result.append(item)
    return result


inputList=[4,5,4,2,3,5]
outputList=removeDuplicates(inputList)
print(outputList)
