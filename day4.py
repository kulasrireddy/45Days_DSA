# #Rotate an array with k positions
# nums = list(map(int, input().split()))
# k = int(input())

# if nums:
#     k = k % len(nums)
#     first = nums[-k:] if k else []
#     last = nums[:-k] if k else nums
#     res = first + last
# else:
#     res = []

# print(res)

#Check if Two Arrays Are Equal
nums1 = list(map(int, input().split()))
nums2 = list(map(int, input().split()))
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
if freq1 == freq2:
    print(True)
else:
    print(False)