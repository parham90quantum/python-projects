import sys
import os
import webbrowser
import cv2
import numpy as np
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QPushButton

# لیست گازهای قابل انفجار
explosive_combinations = [
    {"H2", "O2"},  # هیدروژن و اکسیژن
    {"CH4", "O2"},  # متان و اکسیژن
    {"C3H8", "O2"}  # پروپان و اکسیژن
]

class GasMixerApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("شبیه‌ساز ترکیب گازها")
        self.setGeometry(100, 100, 400, 200)

        self.layout = QVBoxLayout()

        self.label = QLabel("دو گاز را با '+' از هم جدا کنید (مثلاً: H2 + O2):")
        self.layout.addWidget(self.label)

        self.input_field = QLineEdit()
        self.layout.addWidget(self.input_field)

        self.mix_button = QPushButton("ترکیب")
        self.mix_button.clicked.connect(self.process_input)
        self.layout.addWidget(self.mix_button)

        self.result_label = QLabel("")
        self.layout.addWidget(self.result_label)

        self.setLayout(self.layout)

    def process_input(self):
        user_input = self.input_field.text().strip()
        gases = set(user_input.replace(" ", "").split("+"))

        if len(gases) != 2:
            self.result_label.setText("ورودی نامعتبر! دو گاز وارد کنید.")
            return

        if gases in explosive_combinations:
            self.result_label.setText("💥 ترکیب انفجاری! در حال ساخت ویدیو...")
            explosion_video = "generated_explosion.mp4"
            self.generate_explosion_video(explosion_video)
            self.result_label.setText("✅ ویدیو ساخته شد! در حال پخش...")
            self.play_video(explosion_video)
        else:
            self.result_label.setText("✅ ترکیب بی‌خطر. اتفاقی نمی‌افتد.")

    def generate_explosion_video(self, filename):
        width, height = 400, 400
        fps = 24
        duration = 2  # مدت زمان ویدیو (ثانیه)
        total_frames = fps * duration

        # ویدیو بساز
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        video = cv2.VideoWriter(filename, fourcc, fps, (width, height))

        for i in range(total_frames):
            frame = np.zeros((height, width, 3), dtype=np.uint8)

            if i < total_frames // 3:
                # فریم‌های اولیه: نور سفید شدید
                frame[:, :] = (255, 255, 255)
            elif i < 2 * total_frames // 3:
                # فریم‌های میانی: رنگ نارنجی-قرمز
                frame[:, :] = (np.random.randint(200, 255), np.random.randint(50, 100), 0)
            else:
                # فریم‌های آخر: دود سیاه
                frame[:, :] = (np.random.randint(0, 50), np.random.randint(0, 50), np.random.randint(0, 50))

            video.write(frame)

        video.release()

    def play_video(self, filename):
        if os.path.exists(filename):
            webbrowser.open(filename)  # اجرای ویدیو با پلیر پیش‌فرض
        else:
            self.result_label.setText("❌ ویدیو ساخته نشد!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GasMixerApp()
    window.show()
    sys.exit(app.exec_())
