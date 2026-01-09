import RPIO
import logging
from time import sleep

class ConnectionError(Exception):
    """Custom exception for GPIO/PWM connection issues."""
    pass

logger = logging.getLogger(__name__)

class RaspberryPiController:
    """
    Controller for Raspberry Pi GPIO pins using RPIO library.
    Handles PWM for motor control with comprehensive logging and error handling.
    """
    def __init__(self, *gpioPins, frequency=50):
        """
        Initialize the Raspberry Pi Controller.
        
        Args:
            *gpioPins: GPIO pins (BOARD numbering) to initialize.
            frequency (int): PWM frequency in Hz. Default is 50Hz for servos.
        """
        self.motorPins = {}
        try:
            RPIO.setmode(RPIO.BOARD)
            logger.info(f"GPIO mode set to BOARD. Initializing pins: {gpioPins}")
            
            if not gpioPins:
                logger.warning("No GPIO pins provided during initialization.")
                return

            self._setupGPIOPins(gpioPins)
            logger.info("GPIO pins setup successfully.")

            self.motorPins = self._setupPWM(gpioPins, frequency)
            logger.info(f"PWM initialized on pins {list(self.motorPins.keys())} at {frequency}Hz.")
            
        except Exception as e:
            logger.error(f"Failed to initialize RaspberryPiController: {str(e)}", exc_info=True)
            raise ConnectionError(f"Error: Unable to setup Raspberry Pi hardware: {e}")
    
    def _setupGPIOPins(self, gpioPins):
        """Set up the specified GPIO pins as outputs."""
        for pin in gpioPins:
            try:
                RPIO.setup(pin, RPIO.OUT)
                logger.debug(f"Pin {pin} configured as OUTPUT.")
            except Exception as e:
                logger.error(f"Failed to setup pin {pin}: {e}")
                raise
    
    def _setupPWM(self, gpioPins, frequency):
        """Initialize PWM on the specified pins."""
        pwmPins = {}
        for pin in gpioPins:
            try:
                pwm = RPIO.PWM(pin, frequency)
                pwm.start(0)
                pwmPins[pin] = pwm
                logger.debug(f"PWM started on pin {pin} with frequency {frequency}Hz.")
            except Exception as e:
                logger.error(f"Failed to initialize PWM on pin {pin}: {e}")
                raise
        return pwmPins
    
    def _setangle(self, motorPin, angle):
        """
        Set the angle for a specific motor pin.
        
        Args:
            motorPin (int): The GPIO pin for the motor.
            angle (float): Target angle (typically 0-180).
        """
        if motorPin not in self.motorPins:
            logger.error(f"Attempted to set angle on uninitialized pin: {motorPin}")
            return

        try:
            duty = angle / 18 + 2.5
            logger.info(f"Setting pin {motorPin} to angle {angle}° (Duty Cycle: {duty:.2f}%)")

            RPIO.output(motorPin, True)
            self.motorPins[motorPin].ChangeDutyCycle(duty)
            sleep(0.5)

            RPIO.output(motorPin, False)
            self.motorPins[motorPin].ChangeDutyCycle(0)
            logger.debug(f"Pin {motorPin} move complete.")

        except Exception as e:
            logger.error(f"Error setting angle on pin {motorPin}: {e}", exc_info=True)
    
    def cleanup(self):
        """Stop all PWM instances and clean up GPIO state."""
        logger.info("Starting cleanup of RaspberryPiController.")
        try:
            if hasattr(self, 'motorPins'):
                for pin, pwm in self.motorPins.items():
                    try:
                        pwm.stop()
                        logger.debug(f"PWM stopped on pin {pin}.")
                    except Exception as e:
                        logger.warning(f"Error stopping PWM on pin {pin}: {e}")
            
            RPIO.cleanup()
            logger.info("GPIO cleanup successful.")
        except Exception as e:
            logger.error(f"Error during GPIO cleanup: {e}")


    

    