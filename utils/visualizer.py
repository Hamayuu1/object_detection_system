import cv2


class Visualizer:
    def __init__(self):
        self.color_static = (255, 180, 0)
        self.color_moving = (0, 200, 0)
        self.color_text = (255, 255, 255)

    def draw_detections(self, frame, tracked_objects):
        static_count = 0
        moving_count = 0

        for obj in tracked_objects:
            x1, y1, x2, y2 = obj["bbox"]
            cx, cy = obj["center"]
            status = obj["status"]

            if status == "Bergerak":
                color = self.color_moving
                moving_count += 1
            else:
                color = self.color_static
                static_count += 1

            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            cv2.circle(frame, (cx, cy), 4, color, -1)

            label = f"ID {obj['id']} | {obj['class_name']} ({status})"
            (text_w, text_h), baseline = cv2.getTextSize(
                label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1
            )
            label_y = max(y1, text_h + 10)

            cv2.rectangle(
                frame,
                (x1, label_y - text_h - 8),
                (x1 + text_w + 6, label_y + baseline - 4),
                color,
                -1,
            )
            cv2.putText(
                frame,
                label,
                (x1 + 3, label_y - 4),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                self.color_text,
                1,
                cv2.LINE_AA,
            )

        return frame, static_count, moving_count

    def draw_hud(self, frame, fps, static_count, moving_count):
        hud_lines = [
            f"FPS: {fps:.1f}",
            f"Diam: {static_count} | Bergerak: {moving_count}",
        ]
        overlay = frame.copy()
        cv2.rectangle(overlay, (10, 10), (265, 68), (20, 20, 20), -1)
        cv2.addWeighted(overlay, 0.65, frame, 0.35, 0, frame)

        for idx, text in enumerate(hud_lines):
            y_pos = 32 + (idx * 24)
            cv2.putText(
                frame,
                text,
                (20, y_pos),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                self.color_text,
                2,
                cv2.LINE_AA,
            )

        return frame