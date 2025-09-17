def count_vowels_conso(s):
    vowels = 'aeiouAEIOU'
    cnt_vow = 0
    cnt_cons = 0

    for char in s:
        # Check if character is alphabetic
        if ('A' <= char <= 'Z') or ('a' <= char <= 'z'):
            if char in vowels:
                cnt_vow += 1
            else:
                cnt_cons += 1

    return cnt_vow, cnt_cons

# Input
Input = 'hello'
output = count_vowels_conso(Input)
print(output)
