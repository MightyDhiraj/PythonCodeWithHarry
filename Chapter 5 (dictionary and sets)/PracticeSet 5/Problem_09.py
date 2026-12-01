# Can you change the values inside a list which is contained in set S?
# s = {8, 7, 12, "Harry", [1, 2]}


s = {8, 7, 12, "Harry", [1, 2]}

# There is no way to do this. Because sets are unindexed.
# Moreover List cannot make sets---<TypeError: cannot use 'list' as a set element (unhashable type: 'list')>---
# Sets in python require all their elements to be immutable and hashable 
# hash no = required for constant O(1) time