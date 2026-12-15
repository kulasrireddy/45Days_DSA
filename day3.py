# #Count elements greater than average
nums = list(map(int, input().split()))
count = 0
total = sum(nums)
n = len(nums)
for num in nums:
    avg = total / n
    if num > avg:
        count += 1 
print(count)

#Find Leaders in an Array
nums = list(map(int, input().split()))
max_right = float('-inf')
res = []
for i in range(len(nums)-1,-1,-1):
    if nums[i] >= max_right:
        res.append(nums[i])
        max_right = nums[i]
res.reverse()
print(res)

#3 – Maximum Subarray Sum
nums = list(map(int, input().split()))
max_sum = nums[0]
curr_sum = nums[0]
for i in range(1,len(nums)):
    curr_sum = max(nums[i],nums[i]+curr_sum)
    max_sum = max(curr_sum, max_sum)
print(max_sum)