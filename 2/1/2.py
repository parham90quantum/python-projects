import sys
import os
import webbrowser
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
            self.result_label.setText("💥 ترکیب انفجاری! در حال اجرای ویدیو...")
            self.play_explosion_video()
        else:
            self.result_label.setText("✅ ترکیب بی‌خطر. اتفاقی نمی‌افتد.")

    def play_explosion_video(self):
        video_path = os.path.join(os.getcwd(), "explosion.mp4")
        if os.path.exists(video_path):
            webbrowser.open(video_path)  # اجرای ویدیو با پلیر پیش‌فرض
        else:
            self.result_label.setText("❌ فایل explosion.mp4 یافت نشد!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GasMixerApp()
    window.show()
    sys.exit(app.exec_())
