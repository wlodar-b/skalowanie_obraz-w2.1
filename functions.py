import numpy as np

def f1(x):
    return np.sin(x)

def f2(x):
    return np.sin(x**(-1))

def f3(x):
    return np.sign(np.sin(8 * x))

# Generowanie punktuów do wykresu
def generate_points(f, N, x_range):
    x = np.linspace(*x_range, N)
    y = f(x)
    return x, y 

def generate_random_points(f, N, x_range):
    x = np.sort(np.random.normal(loc = np.mean(x_range), scale = 1.0, size = N))
    y = f(x)
    return x, y