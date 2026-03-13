import numpy as np

identity = np.identity(5) # 5x5 kosegen matris or diagonal matris

print(identity)

eye = np.eye(5, k= 1) # kosegen matris olusturup kosegeni k kadar oteler

print(eye)

diag = np.diag([1,2,3,4,5,6]) # kosegene ary icinde verilen sayilari yerlestirir

print(diag)