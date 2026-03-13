import numpy as np

matris = np.random.randint(0,5,(4,4))

matris2 = matris.view() # artik matris2 de yapilan degisiklik matrise de etki eder

matris3 = matris.copy() # artik matris2 de yapilan degisiklik matrise etki etmez kopyalar
