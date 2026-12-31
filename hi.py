n = 10

first, second = 0, 1
for _ in range(n):
    print(first)
    first, second = second, first + second
