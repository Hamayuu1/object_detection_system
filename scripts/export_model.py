import shutil
from pathlib import Path
from ultralytics import YOLO
from config import settings


def export_to_onnx():
    target_path = Path(settings.MODEL_PATH)
    target_path.parent.mkdir(parents=True, exist_ok=True)

    print("Mengunduh dan mengonversi model yolov8n ke format ONNX...")
    model = YOLO("yolov8n.pt")
    exported_file = Path(
        model.export(format="onnx", imgsz=settings.INPUT_SIZE)
    )

    shutil.move(str(exported_file), str(target_path))

    temp_pt = Path("yolov8n.pt")
    if temp_pt.exists():
        temp_pt.unlink()

    print(f"Model ONNX berhasil disimpan di {target_path}")


if __name__ == "__main__":
    export_to_onnx()