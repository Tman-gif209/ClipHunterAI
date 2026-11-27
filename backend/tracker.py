import cv2
import mediapipe as mp


class FaceTracker:

    def __init__(self):
        self.mp_face_detection = mp.solutions.face_detection

        self.detector = (
            self.mp_face_detection.FaceDetection(
                model_selection=1,
                min_detection_confidence=0.5
            )
        )

    def get_face_position(self, frame):

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = self.detector.process(rgb)

        if not results.detections:
            return None

        detection = results.detections[0]

        bbox = (
            detection.location_data
            .relative_bounding_box
        )

        h, w, _ = frame.shape

        x = int(bbox.xmin * w)
        y = int(bbox.ymin * h)

        width = int(bbox.width * w)
        height = int(bbox.height * h)

        center_x = x + (width // 2)
        center_y = y + (height // 2)

        return {
            "x": x,
            "y": y,
            "width": width,
            "height": height,
            "center_x": center_x,
            "center_y": center_y
        }

    def track_video(self, video_path):

        cap = cv2.VideoCapture(video_path)

        positions = []

        while True:

            success, frame = cap.read()

            if not success:
                break

            face = self.get_face_position(frame)

            if face:
                positions.append(face)

        cap.release()

        return positions