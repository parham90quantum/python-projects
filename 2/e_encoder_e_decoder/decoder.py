import base64
import os
from bidi.algorithm import get_display
import arabic_reshaper

def reshape_text(text):
    return get_display(arabic_reshaper.reshape(text))

def decrypt_file(input_path, output_path):
    if not os.path.isfile(input_path):
        print(reshape_text("فایل ورودی پیدا نشد!"))
        return

    with open(input_path, 'rb') as f:
        encoded = f.read()
    decoded = base64.b64decode(encoded)

    with open(output_path, 'wb') as f:
        f.write(decoded)

    print(reshape_text(f"فایل خوشگل رمز گشایی شده در '{output_path}' هست."))
p1=reshape_text("مسیر فایل رمزگذاری‌ شده خوشگل رو وارد کن\n")
p2=reshape_text("لطفا مسیر پوشه‌ای که می‌خوای فایل اصلی اونجا ذخیره بشه رو وارد کن\n")
p3=reshape_text("نام فایل بازیابی‌ شده رو با پسوند بنویس\n")
input_file = input(p1.strip())
output_dir = input(p2.strip())
output_name = input(p3.strip())

output_path = os.path.join(output_dir, output_name)

decrypt_file(input_file, output_path)
