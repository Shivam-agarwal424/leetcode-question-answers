nums = [1, 99, 101, 98, 2, 5, 3, 100, 1, 1]
s = set(nums)
max_count = 0
for num in s:
    if num - 1 not in s:
        count = 1
        while num + 1 in s:
            count += 1
            num += 1
        max_count = max(max_count, count)

print(max_count)
