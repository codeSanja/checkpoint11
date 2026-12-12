#!/usr/bin/env python3
from math import atan2, sqrt, sin, cos, pi
from dataclasses import dataclass


@dataclass
class EndEffectorWorkingSpace:
    Pee_x: float
    Pee_y: float
    Pee_z: float


class ComputeIk(object):

    def __init__(self, DH_parameters):
        self.DH_parameters_ = DH_parameters

    def compute_ik(self, end_effector_pose, theta_2_config, theta_3_config):
        Pee_x = end_effector_pose.Pee_x
        Pee_y = end_effector_pose.Pee_y
        Pee_z = end_effector_pose.Pee_z
        r2 = self.DH_parameters_["r2"]
        r3 = self.DH_parameters_["r3"]

        C3 = (Pee_x**2 + Pee_y**2 + Pee_z**2 - r2**2 - r3**2) / (2.0 * r2 * r3)

        if C3 < -1 or C3 > 1:
            print("theta_3 NOT POSSIBLE, C3="+str(C3))
            return [], False

        S3 = sqrt(1 - C3**2)
        if theta_3_config == "minus":
            S3 = -S3
        theta_3 = atan2(S3, C3)

        h = sqrt(Pee_x**2 + Pee_y**2)
        theta_1 = atan2(Pee_y, Pee_x)
        if theta_2_config == "minus":
            h = -h
            theta_1 = atan2(-Pee_y, -Pee_x)

        theta_2 = atan2(Pee_z, h) - atan2(r3 * S3, r2 + r3 * C3)
        theta_2 = atan2(sin(theta_2), cos(theta_2))

        possible_solution = True
        if theta_2 < -pi/4 or theta_2 > 3*pi/4:
            print(">>> theta_2 NOT POSSIBLE, MIN="+str(-pi/4)+", theta_2="+str(theta_2)+", MAX="+str(3*pi/4))
            possible_solution = False
        if theta_3 < -3*pi/4 or theta_3 > 3*pi/4:
            print(">>> theta_3 NOT POSSIBLE, MIN="+str(-3*pi/4)+", theta_3="+str(theta_3)+", MAX="+str(3*pi/4))
            possible_solution = False

        return [theta_1, theta_2, theta_3], possible_solution


def calculate_ik(Pee_x, Pee_y, Pee_z, DH_parameters, theta_2_config, theta_3_config):
    ik = ComputeIk(DH_parameters)
    end_effector_pose = EndEffectorWorkingSpace(Pee_x=Pee_x, Pee_y=Pee_y, Pee_z=Pee_z)
    thetas, possible_solution = ik.compute_ik(end_effector_pose, theta_2_config, theta_3_config)
    print("Angles thetas solved ="+str(thetas)+" , solution possible = "+str(possible_solution))
    return thetas, possible_solution


if __name__ == '__main__':
    DH_parameters = {"r1": 0.0, "r2": 1.0, "r3": 1.0}

    for theta_2_config in ["plus", "minus"]:
        for theta_3_config in ["plus", "minus"]:
            calculate_ik(0.5, 0.6, 0.7, DH_parameters, theta_2_config, theta_3_config)