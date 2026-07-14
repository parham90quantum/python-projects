import base64
import os
from import_by_parham_quantum.fix_p import reshape_text

def encrypt_file(input_path, output_path):
    # چک کن فایل ورودی وجود داره یا نه
    if not os.path.isfile(input_path):
        print(reshape_text("فایل ورودی پیدا نشد!"))
        return

    # بخون و رمزگذاری کن
    with open(input_path, 'rb') as f:
        data = f.read()
    encoded = base64.b64encode(data)

    # ذخیره در مسیر خروجی
    with open(output_path, 'wb') as f:
        f.write(encoded)

    print(reshape_text(f"فایل خوشگل رمز گشایی شده در '{output_path}' هست."))
p1=reshape_text("مسیر فایل ورودی رو وارد نما\n")
p2=reshape_text("مسیر پوشه خروجی رو وارد کن نما\n")
# ورودی از کاربر
input_file=input(p1.strip())
output_dir=input(p2.strip())
output_name="Encrypted_file.qparham90".strip()

# ترکیب مسیر خروجی
output_path = os.path.join(output_dir, output_name)

encrypt_file(input_file, output_path)

