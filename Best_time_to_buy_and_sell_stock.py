prices = [7,2,1,5,6,4,8]
n = len(prices)
maxi = float("-inf")
min_prices = float("inf")
for i in range(n):
  if prices[i]<min_prices:
    min_prices = prices[i]
  maxi = max(maxi, prices[i] - min_prices)
print(maxi)
