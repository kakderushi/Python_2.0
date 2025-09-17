
'''
OrderedDict:
An orderedDict is a dictionary subclass in python's collections
module that remembers order in which keys were inserted

'''

from collections import OrderedDict

ordered_dict = OrderedDict()

'''
Maintains insertion order of keys (useful for ordered data)
supports dictionary-like operations(get(), pop(), update(), etc)
useful for LRU caches , maintaining logs and preserving JSON Order
'''
from collections import OrderedDict

# Creating an OrderedDict
od = OrderedDict()
od['apple'] = 3
od['banana'] = 5
od['cherry'] = 2

print(od)
# Output: OrderedDict([('apple', 3), ('banana', 5), ('cherry', 2)])

# Iterating through OrderedDict
for key, value in od.items():
    print(key, value)
# Output:
# apple 3
# banana 5
# cherry 2
