def extract_readable_strings(file_path, min_length=4):
    with open(file_path, "rb") as f:
        data = f.read()

    result = []
    current = b""

    for byte in data:
        if 32 <= byte <= 126:  # محدوده کاراکترهای قابل چاپ ASCII
            current += bytes([byte])
        else:
            if len(current) >= min_length:
                result.append(current.decode("ascii"))
            current = b""

    # بررسی آخرین رشته
    if len(current) >= min_length:
        result.append(current.decode("ascii"))

    return result

# ذخیره در فایل متنی
strings = extract_readable_strings("D:\دکستاپ بنده\برنامه نویسی ها\بینایی یا ویژن\ترجمه\input\LCSaveFile1")
with open("D:\دکستاپ بنده\برنامه نویسی ها\بینایی یا ویژن\ترجمه\output\output.txt", "w", encoding="utf-8") as out:
    for line in strings:
        out.write(line + "\n")
