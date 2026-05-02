import serial


class TurretControls:
    def __init__(self, port='/dev/serial0', baud=9600):
        try:
            self.ser = serial.Serial(port, baud, timeout=1)
            self.current_angle = 90
        except Exception as e:
            print(f"UART Error: {e}")
            self.ser = None

    def update_position(self, error, gain=20):
        if not self.ser: return
        self.current_angle = max(0, min(180, int(self.current_angle + (error * gain))))
        self.ser.write(f"{self.current_angle:03}".encode())