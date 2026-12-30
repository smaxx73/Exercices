def dichotomie(f, a, b, eps=1e-10):
    if f(a) * f(b) > 0:
        raise ValueError("f doit changer de signe sur [a, b]")
    while b - a > eps:
        c = (a + b) / 2
        if f(a) * f(c) <= 0:
            b = c
        else:
            a = c
    return (a + b) / 2


def newton(f, df, x0, eps=1e-10, maxiter=100):
    x = x0
    for i in range(maxiter):
        dx = f(x) / df(x)
        x = x - dx
        if abs(dx) < eps:
            return x
    raise RuntimeError("pas de convergence")


def secante(f, x0, x1, eps=1e-10, maxiter=100):
    for i in range(maxiter):
        dx = f(x1) * (x1 - x0) / (f(x1) - f(x0))
        x0, x1 = x1, x1 - dx
        if abs(dx) < eps:
            return x1
    raise RuntimeError("pas de convergence")


def f(x):
    return x ** 2 - 2


def df(x):
    return 2 * x


print(dichotomie(f, 1, 2))
print(newton(f, df, 1))
print(secante(f, 1, 2))
