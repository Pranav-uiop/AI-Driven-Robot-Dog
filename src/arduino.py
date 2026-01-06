from pyfirmata2 import Arduino
from dotenv import load_dotenv
import os 

load_dotenv()

class ArduinoController:
    def __init__(self, port=os.environ.get("PORT")):
        try:
            self.board = Arduino(port)
            self.board.samplingOn()
            self.servos = []
        except:
            raise ValueError("Arduino not found")
    
    def initialiseServos(self, *ServoPins):
        for pin in ServoPins:
            self.servos.append(self.board.get_pin(f"d:{pin}:s"))
    
    def moveServo(self, servoIndex, angle):
        self.servos[servoIndex].write(angle)

    def exitBoard(self):
        self.servos = []
        self.board.exit()
