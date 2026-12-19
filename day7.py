#Count Possible Left Rotations
num = int(input())
count = 0
while num > 0:
    digit = num % 10
    count += 1
    num //= 10
print(count-1)

# #Print Odd Numbers
nums = list(map(int, input().split()))
for num in nums:
    if num % 2 != 0:
        print(num, end= " ")

#Fibonacci Series
n = int(input())
a = 0
b = 1
while n > 0:
    next_num = a + b
    print(a,end="")
    a =b
    b = next_num
    n -= 1
