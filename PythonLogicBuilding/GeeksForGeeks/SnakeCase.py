def snakeCase(self, S, n):
    # Convert to lowercase without using lower()
        lower_case = ""
        for char in S:
            if 'A' <= char <= 'Z':
            # Convert uppercase to lowercase by adding 32 (ASCII conversion)
                lower_case += chr(ord(char) + 32)
            else:
                lower_case += char
    # Convert to snake case by replacing spaces with underscores
        result = ""
        for char in lower_case:
            if char == " ":
                result += "_"
            else:
                result += char
    
        return result
# Code Driver

S=input()
res= snakeCase(S)
print(res)