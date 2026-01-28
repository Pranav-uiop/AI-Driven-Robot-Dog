import os
from math import acos, atan, cos, degrees, pi, sin

from dotenv import load_dotenv

load_dotenv()


class inverseKinematics:
    def __init__(self, l1=float(os.environ.get("L1")), l2=float(os.environ.get("L2"))):
        self.l1 = l1
        self.l2 = l2

    def calculatePositionsFromJointAngles(self, theta1, theta2):
        theta1 = abs(theta1)
        theta2 = 180 - abs(theta2)
        x = self.l1 * cos(theta1) + self.l2 * cos(theta1 + theta2)
        y = self.l1 * sin(theta1) + self.l2 * sin(theta1 + theta2)
        return x, y

    def calculateJointAngles(self, x, y):
        numerator = pow(x, 2) + pow(y, 2) - pow(self.l1, 2) - pow(self.l2, 2)
        denominator = 2 * self.l1 * self.l2
        denominator = 2 * self.l1 * self.l2
        cos_theta2 = numerator / denominator

        if cos_theta2 > 1 or cos_theta2 < -1:
            raise ValueError(f"Point ({x}, {y}) is unreachable.")
        theta2 = pi - acos(cos_theta2)

        try:
            gamma = atan(y / x)
        except ZeroDivisionError:
            raise ValueError(f"Point ({x}, {y}) is unreachable.")

        beta = atan(self.l2 * sin(theta2) / (self.l1 + self.l2 * cos(theta2)))
        theta1 = gamma - beta

        return abs(degrees(theta1)), 180 - abs(degrees(theta2))
