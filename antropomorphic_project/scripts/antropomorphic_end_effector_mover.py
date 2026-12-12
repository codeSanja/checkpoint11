#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Vector3
from planar_3dof_control.msg import EndEffector
from antropomorphic_project.move_joints import JointMover
from antropomorphic_project.rviz_marker import MarkerBasics


class AntropomorphicEndEffectorMover(object):

    def __init__(self):
        self.goal = Vector3()
        self.real = Vector3()

        self.markerbasics_object = MarkerBasics()
        self.unique_marker_index = 0
        self.robot_mover = JointMover()

        rospy.Subscriber("/ee_pose_commands", EndEffector, self.ee_pose_commands_clb, queue_size=1)
        rospy.Subscriber("/end_effector_real_pose", Vector3, self.end_effector_real_pose_clb, queue_size=1)

    def ee_pose_commands_clb(self, msg):
        self.goal = msg.ee_xy_theta
        rospy.loginfo_throttle(1.0, "GOAL x="+str(round(self.goal.x, 3))+" y="+str(round(self.goal.y, 3))+" z="+str(round(self.goal.z, 3))+" elbow="+msg.elbow_policy.data)

    def end_effector_real_pose_clb(self, msg):
        self.real = msg
        rospy.loginfo_throttle(1.0, "REAL x="+str(self.real.x)+" y="+str(self.real.y)+" z="+str(self.real.z))


if __name__ == '__main__':
    rospy.init_node('antropomorphic_end_effector_mover')
    mover = AntropomorphicEndEffectorMover()
    rospy.spin()