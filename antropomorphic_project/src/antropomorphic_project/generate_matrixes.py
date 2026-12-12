#!/usr/bin/env python3
from sympy import Matrix, Symbol, cos, sin, preview

theta_i = Symbol("theta_i")
alpha_i = Symbol("alpha_i")
r_i = Symbol("r_i")
d_i = Symbol("d_i")

DH_Matrix_Generic = Matrix([
    [cos(theta_i), -sin(theta_i)*cos(alpha_i), sin(theta_i)*sin(alpha_i), r_i*cos(theta_i)],
    [sin(theta_i), cos(theta_i)*cos(alpha_i), -cos(theta_i)*sin(alpha_i), r_i*sin(theta_i)],
    [0, sin(alpha_i), cos(alpha_i), d_i],
    [0, 0, 0, 1]])

if __name__ == '__main__':
    print(DH_Matrix_Generic)
    preview(DH_Matrix_Generic, viewer='file', filename="DH_generic.png", dvioptions=['-D', '300'])