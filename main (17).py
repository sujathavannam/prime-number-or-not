def primenumber(n):
    cnt=0
    if n<=1:
        return "not a primenumber"
    for i in range(2,n):
        if n%i==0:
            return "not primenumber"
    return "primenumber"
n=int(input())
print(primenumber(n))