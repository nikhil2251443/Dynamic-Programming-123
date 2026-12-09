def stairstabulation(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    elif n==2:
        return 2
    L=[]
    L.append(1)
    L.append(2)
    for i in range(n-2):
        L.append(L[-1]+L[-2])
    return L[-1]
memo={}
memo[0]=0
memo[1]=1
memo[2]=2
def stairsmemo(n):
    if n in memo:
        return memo[n]
    a=stairsmemo(n-1)+stairsmemo(n-2)
    memo[n]=a
    return a
print(stairsmemo(100))