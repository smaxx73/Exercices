from math import exp

x = 0.5
for n in range(20):
    x = exp(x) / (1 + exp(x))
print(x)
