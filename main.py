import numpy as np
from functions import f1, f2, f3, generate_points
from kernels import h1, h2, h3
from utilities import interpolate_1d, MSE, plot_results


print("Start programu")



# Parametry
N = 100
x_range = (-np.pi, np.pi)
scale_factors = [2, 4, 10]
functions = [(f1, 'f1'), (f2, 'f2'), (f3, 'f3')]
kernels = [(h1, 'h1'), (h2, 'h2'), (h3, 'h3')]

# Eksperymenty
for f, fname in functions:
    x, y = generate_points(f, N, x_range)
    for k, kname in kernels:
        for s in scale_factors:
            print(f"Interpoluję {fname} z {kname}, skala {s}")
            x_new, y_new = interpolate_1d(x, y, k, s)
            mse = MSE(f(x_new), y_new)
            title = f'{fname} + {kname}, skala {s}, MSE={mse:.4f}'
            plot_results(x, y, x_new, y_new, title)
