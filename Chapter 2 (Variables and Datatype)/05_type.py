a = 5
t = type(a) # <class "int>
print(t)

a = "31.5"
t = type(a) # <class "int>
print(t)

b = float(a) # but the type should be float
t = type(b)
print(t)


print( )
p = str(31) # integer to string conversion
q = int('32') # string to integer conversion
r = float(32) # integer to float conversion

print(type(p))
print(type(q))
print(type(r))