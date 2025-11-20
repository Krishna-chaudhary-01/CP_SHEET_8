def pythagorus(a,b):
    c_squared=a*a+b*b
    c=c_squared**0.5
    return c
a=float(input())
b=float(input())
print(pythagorus(a,b))