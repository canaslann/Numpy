import numpy as np

matris = np.random.randint(0,10, (5,5))

print(matris[matris>5]) # matriste 5 ten buyuk olan degerleri verir

print(matris[matris == 5])
print(matris[matris != 5])
print(matris[matris == 5])


print(matris[(matris % 2 == 0) & (matris != 0)]) # and = & , or = |

