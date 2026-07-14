import pyreadstat
import configparser

# مسیر ورودی و خروجی
sav_path = r"E:\فایل های ریکاوری\SaveGames\76561199581399456_Backup_0.sav"
ini_output_path = "D:\دکستاپ بنده\برنامه نویسی ها\بینایی یا ویژن\تبدیل فایل ها\output\sav.ini"

# خواندن فایل sav و متادیتا
df, meta = pyreadstat.read_sav(sav_path)

# ایجاد فایل ini
config = configparser.ConfigParser()

# بخش مربوط به ستون‌ها
config['columns'] = {}
for name in meta.column_names:
    label = meta.column_labels_dict.get(name, '')
    config['columns'][name] = label

# بخش مربوط به نوع داده
config['types'] = {}
for name in meta.column_names:
    dtype = str(df[name].dtype)
    config['types'][name] = dtype

# نوشتن به فایل ini
with open(ini_output_path, 'w', encoding='utf-8') as configfile:
    config.write(configfile)

print(f"✅ ساختار فایل .sav در {ini_output_path} ذخیره شد.")
