# Loop through a dictionay

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

for x in thisdict:
    print(x)   # it will return the keys
    
# print the values from the dict

for x in thisdict:
    print(thisdict[x])
    
    
    
    
    
for x in thisdict.values():
  print(x)
  
  
  
  
for x in thisdict.keys():
  print(x)
  
  
  
  # return items which consists of keys and values
  
  for x, y in thisdict.items():
      print(x,y)
