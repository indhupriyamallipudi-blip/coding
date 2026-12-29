def getsum(n):
    sum = 0
    while n > 0:
        rem = n % 10
        sum += rem * rem
        n //= 10
    return sum

def ishappy(n):
    while n != 1 and n != 4:
        n = getsum(n)

    return n == 1

n = int(input())

for i in range(1, n + 1):
    if ishappy(i):
        print(i, end=" ")