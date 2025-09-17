'''
Problem Statement: Given an array of integers, rearrange the elements so that
all multiples of 10 appear at the end of the array. The order of the non-multiples
of 10 should remain the same.
Example: Input: Arr = [10, 12, 5, 40, 30, 7, 5, 9, 10]
Output: [12, 5, 7, 5, 9, 10, 40, 30, 10]
Explanation: All numbers which are not multiples of 10 stay in their
original
positions, and the multiples of 10 (10, 40, 30, 10) are moved to the end.
'''
arr=list(map(int, input().split()))


def rearrange(arr):
    non_multiples = []  # Stores numbers that are NOT multiples of 10
    multiples = []  # Stores numbers that ARE multiples of 10

    for num in arr:
        if num % 10 == 0:
            multiples.append(num)  # Add multiples of 10 to a separate list
        else:
            non_multiples.append(num)  # Add other numbers to another list

    return non_multiples + multiples  # Combine both list

# Printing result
print(rearrange(arr))
  