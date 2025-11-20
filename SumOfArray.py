def SumOfArray(a):
    sum=0
    for i in a:
        sum=sum+i
    return sum
a=list(map(int,input().split()))
print(SumOfArray(a))