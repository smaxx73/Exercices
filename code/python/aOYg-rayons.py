n = 20
E = linspace(0, 1, 101)
jacobi = []
gauss_seidel = []
for epsilon in E:
    A = epsmatrice(n, epsilon)
    jacobi.append(rs(eye(n) - A))
    M = tril(A)
    gauss_seidel.append(rs(solve(M, M - A)))
plot(E, jacobi, label="Jacobi")
plot(E, gauss_seidel, label="Gauss-Seidel")
plot(E, ones(101), "k--")
legend()
show()
