l = [-2,1,-3,4,-1,2,1,-5,4]
maxi = float("-inf")
total = 0
n = len(l)
for i in range(n):
  total += l[i]
  if total<0:
    total = 0
  maxi = max(maxi, total)
print(maxi)
