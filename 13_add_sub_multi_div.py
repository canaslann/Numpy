import numpy as np

m1 = np.ones((5,5))
m1 = m1.astype("int16")
m2 = np.full((5,5), 19)

print(m1 * 4)

print(m2 + 3)

print(m2 + m1)

matris = np.arange(1,10).reshape((3,3))

print(matris)

print(m2 / (m1*19))
