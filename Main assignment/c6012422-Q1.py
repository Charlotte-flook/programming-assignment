# import libraries
import numpy as np
import sympy as sp
from sympy.abc import x

print('Question 1')

# import the csv file
data = np.genfromtxt("input.csv", delimiter=",")
print('\nOriginal data:')
print(data)


# question (a) 
print('\n(a)')

# extract values from column A
a1 = data[0,0]
a2 = data[1,0]
a3 = data[2,0]
a4 = data[3,0]
a5 = data[4,0]

# define the function
f = a1 * sp.cos(a2*x + a3) + a4 * sp.exp(-a5*x)

# (i) calculate f(7)
print('\n(i) f(7):')
print(f.subs(x, 7))

# (ii) calculate the second derivative
print('\n(ii) second derivative:')
print(sp.diff(f, x, 2))

# (iii) calculate the definite integral
print('\n(iii) definite integral:')
print(sp.integrate(f, [x, sp.pi, 2*sp.sqrt(10)]).evalf())


# question (b)
print('\n(b)')

#create the 5x5 matrix with columns B-F
A = data[:, 1:6]

print('\nmatrix A:')
print(A)


# i. calculate A to the power of 4
print('\n(i.) A to the power of 4:')
print(np.linalg.matrix_power(A,4))

# ii. calculate the determinant of A
print('\n(ii.) determinant of A:')
print(np.linalg.det(A))

# iii. calculate the inverse of A
print('\n(iii.) inverse of A:')
print(np.linalg.inv(A))

# iv. calculate the eigenvalues of A
print('\n(iv) eigenvalues of A')
l, v = np.linalg.eig(A)
print(l)

# part (b) v. the eigenvectors of matrix A
print('\n(v) eigenvectors of A')
print(v)
