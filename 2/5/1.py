import re

# باز کردن فایل به صورت باینری
with open("D:\دکستاپ بنده\برنامه نویسی ها\بینایی یا ویژن\باز گرداندن فایل های کروم\Session_13395491914789298", "rb") as f:
    data = f.read()

# پیدا کردن آدرس‌های URL
urls = re.findall(b'https?://[^\x00\s"]+', data)

# چاپ لینک‌ها
for url in urls:
    try:
        print(url.decode('utf-8', errors='ignore'))
    except UnicodeDecodeError:
        continue
