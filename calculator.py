def Calculator(a,b,c):
    if b=="+":
        return a+c
    elif b=='-':
        return a-c
    elif b=='*':
        return a*c
    elif b=='/':
        return a/c
a=int(input())
b=input()
c=int(input())
print(Calculator(a,b,c))