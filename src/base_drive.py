from abc import ABC, abstractmethod
from math import cos, sin


class BaseDrive(ABC):
    @abstractmethod
    def velocities(self, command):
        pass

    def step(self, pose, command, dt):
        x, y, angle = pose
        vx, vy, omega = self.velocities(command)

        x += (vx * cos(angle) - vy * sin(angle)) * dt
        y += (vx * sin(angle) + vy * cos(angle)) * dt
        angle += omega * dt

        return x, y, angle


class DiffDrive(BaseDrive):
    def velocities(self, command):
        vx, omega = command
        return vx, 0, omega


class OmniDrive(BaseDrive):
    def velocities(self, command):
        return command
