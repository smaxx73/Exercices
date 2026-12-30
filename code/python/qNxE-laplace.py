def laplace(lam):
    if rand() < 0.5:
        X = 1
    else:
        X = -1
    Y = 1 - rand()
    return X * log(Y) / lam
