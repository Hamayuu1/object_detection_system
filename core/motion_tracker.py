import math
import cv2
from config import settings
from core.camera_stream import CameraStream
from core.detector import ObjectDetector


class MotionTracker:
    def __init__(
        self,
        motion_threshold=settings.MOTION_THRESHOLD,
        max_disappeared=settings.MAX_DISAPPEARED_FRAMES,
    ):
        self.motion_threshold = motion_threshold
        self.max_disappeared = max_disappeared
        self.positions = {}
        self.disappeared = {}

    def update(self, detections):
        tracked_objects = []
        active_ids = set()

        for item in detections:
            obj_id = item["id"]
            x1, y1, x2, y2 = item["bbox"]
            cx = (x1 + x2) / 2.0
            cy = (y1 + y2) / 2.0

            active_ids.add(obj_id)
            self.disappeared[obj_id] = 0

            status = "Diam"
            distance = 0.0

            if obj_id in self.positions:
                prev_cx, prev_cy = self.positions[obj_id]
                distance = math.hypot(cx - prev_cx, cy - prev_cy)
                if distance > self.motion_threshold:
                    status = "Bergerak"

            self.positions[obj_id] = (cx, cy)

            enriched_item = item.copy()
            enriched_item["center"] = (int(cx), int(cy))
            enriched_item["distance"] = round(distance, 2)
            enriched_item["status"] = status
            tracked_objects.append(enriched_item)

        self._cleanup_stale_ids(active_ids)
        return tracked_objects

    def _cleanup_stale_ids(self, active_ids):
        stale_ids = [
            obj_id for obj_id in self.positions if obj_id not in active_ids
        ]
        for obj_id in stale_ids:
            self.disappeared[obj_id] += 1
            if self.disappeared[obj_id] > self.max_disappeared:
                del self.positions[obj_id]
                del self.disappeared[obj_id]


if __name__ == "__main__":
    stream = CameraStream().start()
    detector = ObjectDetector()
    tracker = MotionTracker()

    try:
        while True:
            berhasil, frame = stream.read()
            if not berhasil or frame is None:
                continue

            deteksi = detector.detect_and_track(frame)
            hasil_lacak = tracker.update(deteksi)

            for obj in hasil_lacak:
                print(
                    f"ID {obj['id']} | {obj['class_name']} | "
                    f"Status: {obj['status']} (geser {obj['distance']} px)"
                )

            cv2.imshow("Uji Modul Pelacak Gerak (Tekan Q untuk Keluar)", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        stream.stop()
        cv2.destroyAllWindows()