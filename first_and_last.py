nums = [3,4,4,4,8,9,9,10,12,12,14,15]
def lower_bound(nums, target):
  n = len(nums)
  lb = -1
  low = 0
  high = n-1
  while low<=high:
    mid = (low+high)//2
    if nums[mid]>=target:
      lb = mid
      high = mid - 1
    else:
      low = mid+1
  return lb

def upper_bound(nums,target):
  n = len(nums)
  ub = -1
  low = 0, high = n-1
  while low<=high:
    mid = (low+high)//2
    if nums[mid]>target:
      ub = mid
      high = mid-1
    else:
      low = mid+1
  return ub

lb = lower_bound(nums,target)
ub = upper_bound(nums,target)

return [lb,ub-1]
