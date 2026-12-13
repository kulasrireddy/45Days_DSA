# #Day1 we complete all the all basic problems of dsa

#1. Largest number in array
nums = list(map(int, input().split()))
largest = float('-inf')
for num in nums:
    if num > largest:
        largest = num
print(largest)

#2. Smallest number in array
nums = list(map(int, input().split()))
smallest = float('inf')
for num in nums:
    if num < smallest:
        smallest = num
print(smallest)

#3. Count even and odd numbers in array
nums = list(map(int, input().split()))
even = 0
odd = 0
for num in nums:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1
print("Even:",even)
print("Odd:",odd)

#4. Reverse an array
nums = list(map(int, input().split()))
i = 0
j = len(nums) - 1
while i < j:
    nums[i], nums[j] = nums[j], nums[i]
    i += 1
    j -= 1
print(nums)

#5.sum of array elements
nums = list(map(int, input().split()))
count = 0
for num in nums:
    count += num
print(count)

#6. count positive, negative, and zeros
nums = list(map(int, input().split()))
pos = 0
neg = 0
zero = 0
for num in nums:
    if num > 0:
        pos += 1
    elif num < 0:
        neg += 1
    else:
        zero += 1
print("Positive:",pos)
print("Negative:",neg)
print("Zeros:",zero)

# 7. Second largest
nums = list(map(int, input().split()))
largest = float('-inf')
second_largest = float('-inf')
for num in nums:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num
print(second_largest)

# 8. Check whether array is sorted
nums = list(map(int, input().split()))
for i in range(len(nums)-1):
    if nums[i] > nums[i+1]:
        print(False)
        break
else:
    print(True)

# 9.Remove duplicates from sorted array
nums = list(map(int, input().split()))
i = 0
for j in range(1, len(nums)):
    if nums[j] != nums[i]:
        i += 1
        nums[i] = nums[j]
print(nums[:i+1])

# 10. Move all zeros to end
nums = list(map(int, input().split()))
i = 0
for j in range(len(nums)):
    if nums[j] != 0:
        nums[i], nums[j] = nums[j], nums[i]
        i += 1
print(nums)

# 11.Missing Number
# range is 0 to n
nums = list(map(int, input().split()))
n = len(nums)
except_sum = n * (n+1) // 2
actual = 0
for num in nums:
    actual += num
print(except_sum - actual)

# no range(missing)(using for loop)
nums = list(map(int, input().split()))
nums.sort()
start = nums[0]
end = nums[-1]
for i in range(start, end+1):
    if i not in nums:
        print(i)
        break
else:
    print(-1)
#(no range)(using set method)(missing number)
nums = list(map(int, input().split()))
nums.sort()
start = nums[0]
end = nums[-1]
seen = set(nums)
for i in range(start, end+1):
    if i not in seen:
        print(i)
        break
else:
    print(-1)

#Missing multiple numbers
nums = list(map(int, input().split()))
nums.sort()
res = []
start = nums[0]
end = nums[-1]
seen = set(nums)
for i in range(start, end+1):
    if i not in seen:
        res.append(i)
print(res)

#12.Find the Second Smallest Element
nums = list(map(int, input().split()))
second_smallest = float('inf')
smallest = float('inf')
for num in nums:
    if num < smallest:
        second_smallest = smallest
        smallest = num
    elif num < second_smallest and num != smallest:
        second_smallest = num
if second_smallest == float('inf'):
    print(-1)
else:
    print(second_smallest)


# 13. Left Rotate an Array by One Position
# with extra space
nums = list(map(int, input().split()))
num = nums[0]
res = []
for i in range(1, len(nums)):
    res.append(nums[i])

res.append(num)
print(res)

# without extra space
nums = list(map(int, input().split()))
if len(nums) <= 0:
    print(-1)
else:
    num = nums[0]
    for i in range(len(nums)-1):
        nums[i] = nums[i+1]
    nums[len(nums)-1] = num
    print(nums)

#14.Two Sum (Sorted Array)
nums = list(map(int, input().split()))
target = int(input())
i = 0
j = len(nums) - 1
while i < j:
    total = nums[i] + nums[j]
    if total == target:
        print([i+1,j+1])
        break
    elif total < target:
        i += 1
    else:
        j -= 1

# 15:Move All Negative Numbers to the Beginning
nums = list(map(int, input().split()))
i = 0
for j in range(len(nums)):
    if nums[j] < 0:
        nums[j], nums[i] = nums[i], nums[j]
        i += 1
print(nums)
