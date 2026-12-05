from pathlib import Path

# Direktori akar proyek
BASE_DIR = Path(__file__).resolve().parent.parent

# Pengaturan kamera lokal
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Pengaturan model deteksi ONNX untuk CPU
MODEL_PATH = str(BASE_DIR / "models" / "yolov8n.onnx")
INPUT_SIZE = 320
CONFIDENCE_THRESHOLD = 0.45

# Pengaturan pelacakan dan ambang batas gerak (dalam satuan piksel)
MOTION_THRESHOLD = 5.0
MAX_DISAPPEARED_FRAMES = 30

# Pengaturan tampilan jendela lokal
WINDOW_TITLE = "Object Detection System - Diam & Bergerak"