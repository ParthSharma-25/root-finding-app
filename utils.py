def create_function(expr):
    def f(x):
        return eval(expr)
    return f
