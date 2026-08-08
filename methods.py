# Bisection Method
def bisection(f, a, b, tol=0.0001, max_iter=50):
    steps = []

    if f(a) * f(b) >= 0:
        return None, steps

    for i in range(1, max_iter + 1):
        c = (a + b) / 2
        steps.append((i, c))

        if abs(f(c)) < tol:
            return c, steps

        if f(a) * f(c) < 0:
            b = c
        else:
            a = c

    return c, steps


# Newton Method
def newton(f, x0, tol=0.0001, max_iter=50):
    steps = []
    h = 0.0001

    for i in range(1, max_iter + 1):
        steps.append((i, x0))
        dfx = (f(x0 + h) - f(x0)) / h

        if dfx == 0:
            return None, steps

        x1 = x0 - f(x0) / dfx

        if abs(x1 - x0) < tol:
            return x1, steps

        x0 = x1

    return x0, steps


# Regula Falsi Method
def regula_falsi(f, a, b, tol=0.0001, max_iter=50):
    steps = []

    if f(a) * f(b) >= 0:
        return None, steps

    for i in range(1, max_iter + 1):
        # False Position Formula
        c = (a * f(b) - b * f(a)) / (f(b) - f(a))
        steps.append((i, c))

        if abs(f(c)) < tol:
            return c, steps

        if f(a) * f(c) < 0:
            b = c
        else:
            a = c

    return c, steps
