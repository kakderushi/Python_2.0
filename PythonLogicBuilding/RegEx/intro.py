'''
A RegEx or regular expression is a sequence of characters that forms a search pattern

RegEx has built in package called re 
'''

import re
txt = "The rain in Spain"
x = re.search("^The.*Spain$", txt)