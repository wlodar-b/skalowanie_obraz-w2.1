import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error

#Interpolacja poprzez splot

def interpolate_1d(x, y, kernel_func, scale_factor):
    x_new = np.linspace(x.min(), x.max(), len(x) * scale_factor)
    y_new = np.zeros_like(x_new)
    for i, xi in enumerate(x_new):
        weights = kernel_func(xi - x)
        weight_sum = np.sum(weights)
        if weight_sum == 0:
            y_new[i] = 0  # lub np.nan, lub y[i % len(y)]
        else:
            y_new[i] = np.sum(weights * y) / weight_sum
    return x_new, y_new


#Obliczanie MSE
def MSE(y_true, y_pred):
    return mean_squared_error(y_true, y_pred)

#Wyswietlanie

def plot_results(x_orig, y_orig, x_interp, y_interp, title):
    plt.figure(figsize=(8, 4))
    plt.plot(x_orig, y_orig, label='Originalna')
    plt.plot(x_interp, y_interp, '-', label='Interpolowana')
    plt.title(title)
    plt.legend()
    plt.grid(1)
    plt.tight_layout()
    plt.show()