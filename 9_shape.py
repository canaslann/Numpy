import numpy as np

# yeniden boyutlandirmada kullanilir

m1 = np.array([[1,2,3],[4,5,6],[7,8,9]])

print(m1.shape) # 3,3
print(m1.size) #9

print(m1.reshape(1,9)) # 1x9 = m1.reshape(9)

