def is_even(x):
    return x%2==0

def sqrt_nonnegative(n):
    if n<0:
        raise ValueError("negative")
    return n**0.5

def add(a,b):
    return a+b

def reciprocal(x):
    if x<=0:
        raise ValueError("must be positive")
    return 1/x