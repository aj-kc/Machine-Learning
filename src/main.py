import sys
import scipy
import numpy as np
import matplotlib
import pandas
import sklearn

print('Python: {}'.format(sys.version))
print('Scipy: {}'.format(scipy.__version__))
print('Numpy: {}'.format(np.__version__))
print('Matplotlib: {}'.format(matplotlib.__version__))
print('Pandas: {}'.format(pandas.__version__))
print('Sklearn: {}'.format(sklearn.__version__))

number_array = np.array([[1,6,54],[21,14,63]])

columnnames = ['one', 'two', 'three']
rownames = ['a', 'b']

dataframe = pandas.DataFrame(number_array, index=rownames, columns=columnnames)
print(dataframe)