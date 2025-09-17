# Accessing items : You can access the items of a dictionay by refering to it's key name
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict["model"]
print(x)


# Get keys : the key() method will return a list of all keys in the dictionay

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
# for keys used keys() method
# for values used values() method
x=thisdict.keys()
print(x)