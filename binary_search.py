l = [2,4,6,7,9,11,18,19]
target = t

def binary_search(nums,t):
  n = len(nums)
  low = 0
  high = n-1
  while low<=high:
    mid = (low+high)//2
    if nums[mid] == target:
      return mid
    elif nums[mid] < target:
      low = mid + 1
    else:
      high = mid - 1
  return -1
