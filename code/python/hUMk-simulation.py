theta = 0.7
lam = theta / (1 - theta)
n = 100000
S = 0
for k in range(n):
    S = S - log(1 - rand()) / lam
print(n / (n + S))
