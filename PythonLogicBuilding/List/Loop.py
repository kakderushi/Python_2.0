#loop through a list

thisList=[
    'apple','banana','cherry'
]

for x in thisList:
    print(x)
    
    
    
# using range() and len() 
thisList=['apple','java','cpp']
for i in range(len(thisList)):
    print(thisList[i])
    
    
    
# using while loop
thisList=['apple','java','cpp']
i=0
while i <len(thisList):
    print(thisList[i])
    i=i+1



# looping using list comprehension

thisList=['apple','orange','rushikehs','ok','radha','krisha']
[print(x) for x in thisList]