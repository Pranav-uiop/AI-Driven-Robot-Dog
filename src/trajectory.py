from .kinematics import inverseKinematics
from .raspberry import RaspberryPiController


class TrajectoryGenerator:
    def __init__(self):
        self.controller = RaspberryPiController()
        self.ik = inverseKinematics()

    def generateTriangularTrajectory(self):
        ...
