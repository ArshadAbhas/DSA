nums = [5,-3,5]
curr = nums[0]
maxsum = nums[0]
minsum = nums[0]
curr2 = nums[0]
for i in range(1, len(nums)):
    curr = max(nums[i], nums[i] + curr)
    maxsum = max(curr, maxsum)
    curr2 = min(nums[i], nums[i] + curr2)
    minsum = min(minsum, curr2)
print(maxsum)
print(minsum)
if maxsum < 0:
    print(maxsum
    )
else:
    a = maxsum if (maxsum > (sum(nums) - minsum)) else sum(nums) - minsum
    print(a)