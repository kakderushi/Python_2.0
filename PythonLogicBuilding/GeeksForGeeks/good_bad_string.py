
'''
In this problem, a String S is composed of lowercase alphabets and wildcard characters i.e. '?'. Here, '?' can be replaced by any of the lowercase alphabets. Now you have to classify the given String on the basis of following rules:

If there are more than 3 consonants together or more than 5 vowels together, the String is considered to be "BAD". A String is considered "GOOD" only if it is not “BAD”.

NOTE: String is considered as "BAD" if the above condition is satisfied even once. Else it is "GOOD" and the task is to make the string "BAD".

S = aeioup??
Output:
1
Explanation: The String doesn't contain more
than 3 consonants or more than 5 vowels together.
So, it's a GOOD string.


S = bcdaeiou??
Output:
0
Explanation: The String contains the
Substring "aeiou??" which counts as 7
vowels together. So, it's a BAD string.

'''
def good_bad_string(s):
    vow=0
    cons=0
    for i in s:
        if i in 'aeiou':
            vow+=1
            cons=0
        elif i=='?':
            vow+=1
            cons+=1
        else:
            cons+=1
            vow=0
        if cons > 3 or vow >5:
            return 0
    return 1
# dynamic input 
S=input()
res=good_bad_string(S)
print(res)