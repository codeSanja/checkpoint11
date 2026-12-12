#!/usr/bin/env python3
from math import sqrt
import rospy
from geometry_msgs.msg import Vector3
from planar_3dof_control.msg import EndEffector
from antropomorphic_project.move_joints import JointMover
from antropomorphic_project.rviz_marker import MarkerBasics
from antropomorphic_project.ik_antropomorphic_arm import calculate_ik


class AntropomorphicEndEffectorMover(object):

    def __init__(self):
        self.goal = None
        self.real = None
        self.DH_parameters = {"r1": 0.0, "r2": 1.0, "r3": 1.0}

        self.markerbasics_object = MarkerBasics()
        self.unique_marker_index = 0
        self.robot_mover = JointMover()

        rospy.Subscriber("/ee_pose_commands", EndEffector, self.ee_pose_commands_clb, queue_size=1)
        rospy.Subscriber("/end_effector_real_pose", Vector3, self.end_effector_real_pose_clb, queue_size=1)

    def ee_pose_commands_clb(self, msg):
        self.goal = msg.ee_xy_theta
        requested = msg.elbow_policy.data.split("-")
        configs = [requested, ["plus", "minus"], ["plus", "plus"], ["minus", "plus"], ["minus", "minus"]]

        for config in configs:
            thetas, possible_solution = calculate_ik(self.goal.x, self.goal.y, self.goal.z, self.DH_parameters, config[0], config[1])
            if possible_solution:
                self.robot_mover.move_all_joints(thetas[0], thetas[1], thetas[2])
                self.markerbasics_object.publish_point(self.goal.x, self.goal.y, self.goal.z, self.unique_marker_index)
                self.unique_marker_index += 1
                return

        rospy.logerr("NO POSSIBLE SOLUTION FOUND, robot can't reach that point")

    def end_effector_real_pose_clb(self, msg):
        self.real = msg
        if self.goal is None:
            rospy.loginfo_throttle(1.0, "Waiting for the first goal")
            return

        distance = sqrt((self.goal.x - self.real.x)**2 + (self.goal.y - self.real.y)**2 + (self.goal.z - self.real.z)**2)
        rospy.loginfo_throttle(1.0, "GOAL=["+str(round(self.goal.x, 3))+", "+str(round(self.goal.y, 3))+", "+str(round(self.goal.z, 3))+"] REAL=["+str(self.real.x)+", "+str(self.real.y)+", "+str(self.real.z)+"] DISTANCE="+str(round(distance, 3)))


if __name__ == '__main__':
    rospy.init_node('antropomorphic_end_effector_mover')
    mover = AntropomorphicEndEffectorMover()
    rospy.spin()