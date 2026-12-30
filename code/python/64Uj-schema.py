from math import sin


def f(t, y):
    return sin((t + y) ** 2)


N = 10 ** 6
h = 1 / N
y = 0
for n in range(N):
    t = n * h
    k1 = f(t, y)
    k2 = f(t + 2 * h / 3, y + 2 * h / 3 * k1)
    y = y + h / 4 * (k1 + 3 * k2)
print(y)
