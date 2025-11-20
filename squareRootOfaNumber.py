import math
def square_root(a):
    if a<0:
        return -1
    root=math.isqrt(a)
    if root*root==a:
        return root
    else:
        return -1
a=int(input())
print(square_root(a))