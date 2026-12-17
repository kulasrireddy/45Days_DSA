#1 – Longest Consecutive Sequence
nums = list(map(int, input().split()))
nums.sort()
if len(nums) == 0:
    print(0)
else:
    count = 1
    max_count = 1
    for i in range(1,len(nums)):
        if nums[i] == nums[i-1]:
            continue
        elif nums[i] == nums[i-1]+1:
            count += 1
        else:
            count = 1
        max_count = max(max_count, count)
    print(max_count)

#3 - Two sum using hashing
nums = list(map(int, input().split()))
target = int(input())
freq = {}
for i in range(len(nums)):
    diff = target - nums[i]

    if diff in freq:
        print(freq[diff], i)
    freq[nums[i]] = i


