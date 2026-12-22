import sys
import matplotlib.pyplot as plt
from matplotlib.pyplot import hist, plot
import scipy
import numpy as np
import matplotlib
import pandas
import sklearn
import csv
from pandas.plotting import scatter_matrix

print('Python: {}'.format(sys.version))
print('Scipy: {}'.format(scipy.__version__))
print('Numpy: {}'.format(np.__version__))
print('Matplotlib: {}'.format(matplotlib.__version__))
print('Pandas: {}'.format(pandas.__version__))
print('Sklearn: {}'.format(sklearn.__version__))

# Create NumPy array and initialise a dataframe and print result
number_array = np.array([[1,6,54],[21,14,63]])

columnnames = ['one', 'two', 'three']
rownames = ['a', 'b']

dataframe = pandas.DataFrame(number_array, index=rownames, columns=columnnames)
print(dataframe)

# Loading CSV using url and Pandas
url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
names = ['preg', 'plas', 'pres', 'skin', 'test', 'mass', 'pedi', 'age', 'class']

# Pandas methods to understand data with descriptive statistics
data = pandas.read_csv(url, names = names)
description = data.describe()
first_rows = data.head()
correlation = data.corr()

print(data)
print(description)
print(first_rows)
print(correlation)

# # Loading CSV using standard library
# with open('username.csv') as csvfile:
#     python_data = csv.reader(csvfile)
#     for row in python_data:
#         print(', '.join(row))

# # Loading CSV using NumPy
# numpy_data = np.loadtxt(
#     'username.csv',
#     dtype=str,
#     delimiter=';',
#     skiprows=1,
#     usecols=(0, 1, 2, 3),
# )

# print(numpy_data)

# # Create histogram, and scatter plot matrix.
hist(data)
scatter_matrix(data)
box_plot = data.plot.box()

plt.show()