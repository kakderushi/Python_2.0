'''
The zip() function in Python is used to combine two or more iterables (such as lists, tuples, etc.) into an iterator of tuples. 
Each tuple contains elements from the iterables that are at the same index.
'''

# EXample of two lists

names=['Alice','bob','charlie']
ages=[23,45,89]

zipped=zip(names,ages)
# converting the zip object to a list to see the result
zipped_list=list(zipped)

print(zipped_list)


#using more than two iterables

names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 35]
cities = ['New York', 'Los Angeles', 'Chicago']

zipped = zip(names, ages, cities)

zipped_list = list(zipped)
print(zipped_list)


# unequal length iterables
# if the input iterbles have unequal lengths zip() will stop at the shortest iterable
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30]

zipped = zip(names, ages)

zipped_list = list(zipped)
print(zipped_list)




'''

#Common Use Cases of zip()

Pairing data: Combining two lists into pairs (e.g., combining names with ages).
Parallel iteration: Iterating over multiple iterables simultaneously.
Unzipping: Separating a zipped iterable back into its original components.

'''


# Example of parallel iteration

#You can use zip() in a for loop to iterate over multiple iterables simultaneously:

names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 35]

for name, age in zip(names, ages):
    print(f"{name} is {age} years old.")
