import time
import cv2
from config import settings
from core.camera_stream import CameraStream
from core.detector import ObjectDetector
from core.motion_tracker import MotionTracker
from utils.visualizer import Visualizer


def main():
    stream = CameraStream().start()
    detector = ObjectDetector()
    tracker = MotionTracker()
    visualizer = Visualizer()

    prev_time = time.perf_counter()

    try:
        while True:
            berhasil, frame = stream.read()
            if not berhasil or frame is None:
                continue

            detections = detector.detect_and_track(frame)
            tracked_objects = tracker.update(detections)

            current_time = time.perf_counter()
            elapsed = current_time - prev_time
            fps = 1.0 / elapsed if elapsed > 0 else 0.0
            prev_time = current_time

            frame, static_count, moving_count = visualizer.draw_detections(
                frame, tracked_objects
            )
            frame = visualizer.draw_hud(frame, fps, static_count, moving_count)

            cv2.imshow(settings.WINDOW_TITLE, frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        stream.stop()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()