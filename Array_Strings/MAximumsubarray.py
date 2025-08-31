nums = [-2,1,-3,4,-1,2,1,-5,4]
l = [-2]
curr = nums[0]
maxsum = nums[0]
for i in range(1, len(nums)):
    curr = max(nums[i], curr + nums[i])
    l.append(curr)
print(max(l))
