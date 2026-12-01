# What will be the length of following set S:
#     s = Set()
#     s.add(20)
#     s.add(20.0)
#     s.add('20') # length of s after these operations?


s = set()  # NB: in python 1.0 = 1 => True
s.add(20)
s.add(20.0)
s.add('20')

print(len(s))
print(s)