from pathlib import Path
import cv2
from ultralytics import YOLO
from config import settings
from core.camera_stream import CameraStream


class ObjectDetector:
    def __init__(
        self,
        model_path=settings.MODEL_PATH,
        conf_threshold=settings.CONFIDENCE_THRESHOLD,
        imgsz=settings.INPUT_SIZE,
    ):
        if not Path(model_path).exists():
            raise FileNotFoundError(
                f"Berkas model tidak ditemukan di {model_path}. Jalankan 'python -m scripts.export_model' terlebih dahulu."
            )

        self.model = YOLO(model_path, task="detect")
        self.conf_threshold = conf_threshold
        self.imgsz = imgsz

    def detect_and_track(self, frame):
        results = self.model.track(
            frame,
            persist=True,
            imgsz=self.imgsz,
            conf=self.conf_threshold,
            tracker="bytetrack.yaml",
            verbose=False,
        )

        detections = []
        boxes = results[0].boxes

        if boxes is None or boxes.id is None:
            return detections

        xyxy_list = boxes.xyxy.cpu().numpy()
        id_list = boxes.id.int().cpu().tolist()
        cls_list = boxes.cls.int().cpu().tolist()
        conf_list = boxes.conf.cpu().tolist()

        for box, obj_id, cls_id, conf in zip(xyxy_list, id_list, cls_list, conf_list):
            x1, y1, x2, y2 = map(int, box)
            detections.append(
                {
                    "id": obj_id,
                    "class_name": self.model.names[cls_id],
                    "confidence": round(float(conf), 2),
                    "bbox": (x1, y1, x2, y2),
                }
            )

        return detections


if __name__ == "__main__":
    detector = ObjectDetector()
    stream = CameraStream().start()

    try:
        while True:
            berhasil, frame = stream.read()
            if not berhasil or frame is None:
                continue

            hasil_deteksi = detector.detect_and_track(frame)
            if hasil_deteksi:
                ringkasan = [
                    f"ID {item['id']}: {item['class_name']} ({item['confidence']})"
                    for item in hasil_deteksi
                ]
                print("Terdeteksi ->", ", ".join(ringkasan))

            cv2.imshow("Uji Modul Deteksi (Tekan Q untuk Keluar)", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        stream.stop()
        cv2.destroyAllWindows()