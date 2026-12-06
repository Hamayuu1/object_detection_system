import threading
import cv2
from config import settings


class CameraStream:
    def __init__(
        self,
        source=settings.CAMERA_INDEX,
        width=settings.FRAME_WIDTH,
        height=settings.FRAME_HEIGHT,
    ):
        self.source = source
        self.cap = cv2.VideoCapture(self.source)

        if not self.cap.isOpened():
            raise RuntimeError(
                f"Kamera pada indeks {self.source} gagal dibuka. Pastikan perangkat terhubung dan tidak dipakai aplikasi lain."
            )

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

        self.ret, self.frame = self.cap.read()
        self.lock = threading.Lock()
        self.running = False
        self.thread = None

    def start(self):
        if self.running:
            return self

        self.running = True
        self.thread = threading.Thread(target=self._update, daemon=True)
        self.thread.start()
        return self

    def _update(self):
        while self.running:
            ret, frame = self.cap.read()
            with self.lock:
                self.ret = ret
                self.frame = frame

    def read(self):
        with self.lock:
            if not self.ret or self.frame is None:
                return False, None
            return self.ret, self.frame.copy()

    def stop(self):
        self.running = False
        if self.thread is not None and self.thread.is_alive():
            self.thread.join(timeout=1.0)
        if self.cap.isOpened():
            self.cap.release()


if __name__ == "__main__":
    stream = CameraStream().start()
    try:
        while True:
            berhasil, frame = stream.read()
            if not berhasil or frame is None:
                continue

            cv2.imshow("Uji Modul Kamera (Tekan Q untuk Keluar)", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        stream.stop()
        cv2.destroyAllWindows()