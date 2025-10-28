import numpy as np

def h1(t):
    return np.where((t >= 0) & (t < 1), 1, 0)

def h2(t):
    return np.where((t >= -0.5) & (t < 0.5), 1, 0)

def h3(t):
    return np.where(np.abs(t) <= 1, 1 - np.abs(t), 0)