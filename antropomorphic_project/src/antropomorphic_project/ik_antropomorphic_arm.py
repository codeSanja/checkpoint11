#!/usr/bin/env python3
from math import atan2, sqrt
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

        return [theta_3], True


if __name__ == '__main__':
    DH_parameters = {"r1": 0.0, "r2": 1.0, "r3": 1.0}
    ik = ComputeIk(DH_parameters)

    P3 = EndEffectorWorkingSpace(Pee_x=0.5, Pee_y=0.6, Pee_z=0.7)
    print(ik.compute_ik(P3, "plus", "plus"))
    print(ik.compute_ik(P3, "plus", "minus"))

    far_point = EndEffectorWorkingSpace(Pee_x=2.0, Pee_y=2.0, Pee_z=0.0)
    print(ik.compute_ik(far_point, "plus", "plus"))