'''

The map() function in python is used to apply a function to each item in an iterble (like a list or tuple) it returns a new iterble with the results

'''

'''
Steps:
1) Takes a function(what you want to do)
2) Takes an iterable(what you want to do it to)
3) Applies the function  to every item in the iterable

'''

#map(function,iteable)

# Example: Doubling Numbers

numbers=[1,2,3,46]
doubled=map(lambda x:x*2,numbers)
print(list(doubled))



# Example2:convert Strings to uppercase
words=['hello','word']
upper_words=map(str.upper,words)
print(list(upper_words))


#Example 3: Add 5 to each number in a tuple

numbers=(10,20,30,40)

def add_five(x):
    return x+5


#use map to apply add_five to each item

result=map(add_five,numbers)
print(list(result))
