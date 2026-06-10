import cv2
import mediapipe as mp
import numpy as np

mp_face_mesh = mp.solutions.face_mesh


class CameraProcessor:

    def __init__(self):

        self.cap = cv2.VideoCapture(0)

        self.face_mesh = mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

    def get_frame(self):

        success, frame = self.cap.read()

        if not success:
            return None, None

        frame = cv2.flip(frame, 1)

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = self.face_mesh.process(rgb)

        analysis_frame = None

        h, w, _ = frame.shape

        if results.multi_face_landmarks:

            face_landmarks = (
                results.multi_face_landmarks[0]
            )

            analysis_frame = frame.copy()

            # -------------------------
            # FACE DETECTION BOX
            # -------------------------

            face_x = []
            face_y = []

            for lm in face_landmarks.landmark:

                face_x.append(
                    int(lm.x * w)
                )

                face_y.append(
                    int(lm.y * h)
                )

            fx1 = max(min(face_x) - 20, 0)
            fy1 = max(min(face_y) - 20, 0)

            fx2 = min(max(face_x) + 20, w)
            fy2 = min(max(face_y) + 20, h)

            cv2.rectangle(
                frame,
                (fx1, fy1),
                (fx2, fy2),
                (0, 255, 0),
                3
            )

            cv2.putText(
                frame,
                "FACE DETECTED",
                (fx1, fy1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            # -------------------------
            # EYE ANALYSIS ONLY
            # -------------------------

            LEFT_EYE = [
                33, 133, 160, 159,
                158, 157, 173, 246
            ]

            RIGHT_EYE = [
                362, 263, 387, 386,
                385, 384, 398, 466
            ]

            left_points = []
            right_points = []

            for idx in LEFT_EYE:

                lm = face_landmarks.landmark[idx]

                x = int(lm.x * w)
                y = int(lm.y * h)

                left_points.append(
                    (x, y)
                )

                cv2.circle(
                    analysis_frame,
                    (x, y),
                    2,
                    (0, 200, 255),
                    -1
                )

            for idx in RIGHT_EYE:

                lm = face_landmarks.landmark[idx]

                x = int(lm.x * w)
                y = int(lm.y * h)

                right_points.append(
                    (x, y)
                )

                cv2.circle(
                    analysis_frame,
                    (x, y),
                    2,
                    (0, 200, 255),
                    -1
                )

            lx = [p[0] for p in left_points]
            ly = [p[1] for p in left_points]

            rx = [p[0] for p in right_points]
            ry = [p[1] for p in right_points]

            cv2.rectangle(
                analysis_frame,
                (min(lx)-10, min(ly)-10),
                (max(lx)+10, max(ly)+10),
                (0, 150, 255),
                2
            )

            cv2.rectangle(
                analysis_frame,
                (min(rx)-10, min(ry)-10),
                (max(rx)+10, max(ry)+10),
                (0, 150, 255),
                2
            )

            cv2.putText(
                analysis_frame,
                "Dual Eye Tracking & ROI Analysis",
                (15, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65,
                (0, 200, 255),
                2
            )

        return frame, analysis_frame