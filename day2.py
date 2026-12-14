# #Two sum
nums = list(map(int, input().split()))
target = int(input())
nums.sort()
i = 0
j = len(nums) - 1
while i < j:
    total = nums[i] + nums[j]
    if total == target:
        print("True")
        break
    elif total < target:
        i += 1
    else:
        j -= 1
else:
    print(False)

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

#Second Largest Distinct Element
nums = list(map(int, input().split()))
second_largest = float('-inf')
largest = float('-inf')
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

#Maximum Consecutive Ones
nums = list(map(int, input().split()))
count = 0
max_count = 0
for i in range(len(nums)):
    if nums[i] == 1:
        count += 1
        max_count = max(count, max_count)
    else:
        count = 0
print(max_count)