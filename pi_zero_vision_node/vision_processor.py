import os
import mediapipe as mp
from picamera2 import Picamera2


class VisionProcessor:
    def __init__(self):
        os.environ['XNNPACK_FORCE_CPU'] = '1'
        self.mp_face = mp.solutions.face_detection.FaceDetection(
            model_selection=0, min_detection_confidence=0.5
        )
        self.picam2 = Picamera2()
        config = self.picam2.create_preview_configuration(
            main={"format": "RGB888", "size": (320, 240)}
        )
        self.picam2.configure(config)
        self.picam2.start()

    def get_frame(self):
        return self.picam2.capture_array()

    def detect_face(self, frame):
        return self.mp_face.process(frame)