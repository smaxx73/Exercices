h = 1e-3
N = round(2 / h)
y = 5
for n in range(N):
    t = (n + 1) * h
    y = y / (1 + h / (1 + t ** 2))
print(y)
