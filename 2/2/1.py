import os

def split_by_size(input_path, output_folder, max_mb=1):
    os.makedirs(output_folder, exist_ok=True)
    max_bytes = max_mb * 1024 * 1024  # تبدیل مگابایت به بایت

    with open(input_path, 'r', encoding='utf-8') as f:
        part = 1
        buffer = []
        size = 0

        for line in f:
            encoded_line = line.encode('utf-8')
            line_size = len(encoded_line)

            if size + line_size > max_bytes:
                output_path = os.path.join(output_folder, f"{os.path.splitext(os.path.basename(input_path))[0]}_part{part}.txt")
                with open(output_path, 'wb') as out:
                    out.writelines(buffer)
                print(f"✅ Created: {output_path} ({size // 1024} KB)")
                part += 1
                buffer = []
                size = 0

            buffer.append(encoded_line)
            size += line_size

        # ذخیره‌ی بخش آخر
        if buffer:
            output_path = os.path.join(output_folder, f"{os.path.splitext(os.path.basename(input_path))[0]}_part{part}.txt")
            with open(output_path, 'wb') as out:
                out.writelines(buffer)
            print(f"✅ Created: {output_path} ({size // 1024} KB)")

# مسیرهای سفارشی
input_file = r"D:\دکستاپ بنده\برنامه نویسی ها\بینایی یا ویژن\محدود کردن 1 فایل به 10000 خط و تبدیلش به چند فایل\INPUT\porn.txt"
output_dir = r"D:\دکستاپ بنده\برنامه نویسی ها\بینایی یا ویژن\محدود کردن 1 فایل به 10000 خط و تبدیلش به چند فایل\UOTPUT"

# اجرای تابع با محدودیت 1 مگابایت
split_by_size(input_file, output_dir, max_mb=0.5)
