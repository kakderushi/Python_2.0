name='Rushikesh kakde'

# split the name into two parts

first_half=name.split()[0]
second_half=name.split()[1]

length=min(len(first_half),len(second_half))


for i in range(length):
    print(first_half[i], second_half[i])
# if the first is longer the print reamaning characters
for i in range(length,len(first_half)):
    print(first_half[i])

for i in range(length,len(second_half)):
    print(second_half[i])
    