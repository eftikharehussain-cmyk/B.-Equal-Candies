# B.-Equal-Candies
t = int(input())
for _ in range(t):
	n = int(input())
	lst = list(map(int, input().split()))
	_min = min(lst)
	count = 0
	for i in range(n):
		if lst[i] != _min:
			count += lst[i] - _min
	print(count)
