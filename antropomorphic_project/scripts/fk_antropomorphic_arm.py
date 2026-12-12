#!/usr/bin/env python3
from antropomorphic_project.generate_matrixes import GenerateMatrixes


if __name__ == '__main__':
    theta_1_val = float(input("Enter the value for theta_1: "))
    theta_2_val = float(input("Enter the value for theta_2: "))
    theta_3_val = float(input("Enter the value for theta_3: "))

    r_2_val = 1.0
    r_3_val = 1.0

    matrixes = GenerateMatrixes()

    A0_3_evaluated = matrixes.A0_3_simplified.subs(matrixes.theta_1, theta_1_val).subs(matrixes.theta_2, theta_2_val).subs(matrixes.theta_3, theta_3_val).subs(matrixes.r_2, r_2_val).subs(matrixes.r_3, r_3_val)

    print("Position Matrix:")
    print(A0_3_evaluated[0:3, 3])
    print("")
    print("Orientation Matrix:")
    print(A0_3_evaluated[0:3, 0:3])

    matrixes.save_image(A0_3_evaluated, "A03_simplify_evaluated")