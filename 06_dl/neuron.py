import numpy as np

x = np.array([1.0, 2.0])
weight = np.array([0.5, 0.25])
bias = 0.5

print("뉴런의 출력:", np.sum(x * weight) + bias)
