#Second largest distinct number
nums = list(map(int, input().split()))
largest = float('-inf')
second_largest = float('-inf')
for num in nums:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num
if second_largest == float('-inf'):
    print(-1)
else:
    print(second_largest)

#Remove duplicates from a sorted array
nums = list(map(int, input().split()))
i = 0
for j in range(1, len(nums)):
    if nums[j] != nums[i]:
        i += 1
        nums[i] = nums[j]
print(nums[:i+1])

#Two Sum – Find the indices of two numbers whose sum equals the target.
nums = list(map(int, input().split()))
target = int(input())
freq = {}
for i in range(len(nums)):
    diff = target - nums[i]

    if diff in freq:
        print([freq[diff], i])
    freq[nums[i]] = i

#Best Time to Buy and Sell Stock
nums = list(map(int, input().split()))
min_price = nums[0]
max_profit = 0
for num in nums:
    if num < min_price:
        min_price = num
    profit = num - min_price
    if profit > max_profit:
        max_profit = profit
print(max_profit)

#Maximum Consecutive Ones
nums = list(map(int, input().split()))
count = 0
max_count = 0
for num in nums:
    if num == 1:
        count += 1
    else:
        count = 0
    max_count = max(count, max_count)
print(max_count)

#Leaders in an Array
nums = list(map(int, input().split()))
max_right = float('-inf')
res = []
for i in range(len(nums)-1,-1,-1):
    if nums[i] >= max_right:
        res.append(nums[i])
        max_right = nums[i]
res.reverse()
print(res)

#Maximum Subarray Sum (Kadane's Algorithm)
nums = list(map(int, input().split()))
max_sum = nums[0]
curr_sum = nums[0]
for i in range(1, len(nums)):
    curr_sum = max(nums[i], curr_sum + nums[i])
    max_sum = max(curr_sum, max_sum)
print(max_sum)

#Rotate Array Right by K Positions
nums = list(map(int, input().split()))
k = int(input())
if k == 0:
    print(nums)
else:
    k = k % len(nums)
    nums[:] = nums[-k:] + nums[:-k]
    print(nums[:])

#Longest Consecutive Sequence
nums = list(map(int, input().split()))
nums.sort()
count = 1
max_count = 1
for i in range(1,len(nums)):
    if nums[i] == nums[i-1]:
        continue
    elif nums[i] == nums[i-1] + 1:
        count += 1
    else:
        count = 1
    max_count = max(count, max_count)
print(max_count)

#Check if Two Arrays Are Equal
nums1 = list(map(int, input().split()))
nums2 = list(map(int, input().split()))
if len(nums1) != len(nums2):
    print(False)
else:
    freq1 = {}
    freq2 = {}
    for i in nums1:
        if i in freq1:
            freq1[i] += 1
        else:
            freq1[i] = 1
    for j in nums2:
        if j in freq2:
            freq2[j] += 1
        else:
            freq2[j] = 1
    print(freq1 == freq2)