import logging
from time import sleep

from adafruit_servokit import ServoKit


class ConnectionError(Exception):
    """Custom exception for GPIO/PWM connection issues."""

    pass


logger = logging.getLogger(__name__)


class RaspberryPiController:
    def __init__(self, channels=16):
        try:
            self.kit = ServoKit(channels=channels)
        except Exception as e:
            logger.error(f"Failed to initialize Raspberry Pi controller: {e}")
            raise ConnectionError("Failed to Connect to I2C Device")

    def setAngle(self, pinIndex, angle, delay=0.5):
        self.kit.servo[pinIndex].angle = angle
        sleep(delay)
