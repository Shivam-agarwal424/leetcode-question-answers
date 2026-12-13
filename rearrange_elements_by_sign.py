nums = [5,10,-3,-1,-10,6]
result = [0]*len(nums)
p = 0
n = 1
for i in range(len(nums)):
  if nums[i]>=0:
    result[p] = nums[i]
    p+=2
  else:
    result[n] = nums[i]
    n+=2

print(result)
