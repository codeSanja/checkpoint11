#!/usr/bin/env python3
from sympy import Matrix, Symbol, cos, sin, pi, preview, trigsimp

theta_i = Symbol("theta_i")
alpha_i = Symbol("alpha_i")
r_i = Symbol("r_i")
d_i = Symbol("d_i")

DH_Matrix_Generic = Matrix([
    [cos(theta_i), -sin(theta_i)*cos(alpha_i), sin(theta_i)*sin(alpha_i), r_i*cos(theta_i)],
    [sin(theta_i), cos(theta_i)*cos(alpha_i), -cos(theta_i)*sin(alpha_i), r_i*sin(theta_i)],
    [0, sin(alpha_i), cos(alpha_i), d_i],
    [0, 0, 0, 1]])


class GenerateMatrixes(object):

    def __init__(self):
        self.theta_1 = Symbol("theta_1")
        self.theta_2 = Symbol("theta_2")
        self.theta_3 = Symbol("theta_3")
        self.r_2 = Symbol("r_2")
        self.r_3 = Symbol("r_3")

        self.A0_1 = self.dh_matrix(theta=self.theta_1, d=0, r=0, alpha=pi/2)
        self.A1_2 = self.dh_matrix(theta=self.theta_2, d=0, r=self.r_2, alpha=0)
        self.A2_3 = self.dh_matrix(theta=self.theta_3, d=0, r=self.r_3, alpha=0)
        self.A0_3 = self.A0_1 * self.A1_2 * self.A2_3
        self.A0_3_simplified = trigsimp(self.A0_3)

    def dh_matrix(self, theta, d, r, alpha):
        return DH_Matrix_Generic.subs(theta_i, theta).subs(d_i, d).subs(r_i, r).subs(alpha_i, alpha)

    def save_image(self, matrix, name):
        preview(matrix, viewer='file', filename=name+".png", dvioptions=['-D', '300'])
        print("Saved "+name+".png")


if __name__ == '__main__':
    matrixes = GenerateMatrixes()
    print(matrixes.A0_3_simplified)
    matrixes.save_image(matrixes.A0_1, "A0_1")
    matrixes.save_image(matrixes.A1_2, "A1_2")
    matrixes.save_image(matrixes.A2_3, "A2_3")
    matrixes.save_image(matrixes.A0_3, "A0_3")
    matrixes.save_image(matrixes.A0_3_simplified, "A0_3_simplified")