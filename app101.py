def FirstSetBit(n):
    if n==0:
        return 0
    rightmostbit=n&-n
    position=1
    while rightmostbit>1:
        rightmostbit>>=1
        position+=1
    return position


n=int(input("Enter a number: "))
result=FirstSetBit(n)
if result==0:
    print("No set bit found")
else:
    print("Position for first set bit is", result)