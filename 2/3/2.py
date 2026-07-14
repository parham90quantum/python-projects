import cv2
import os
import numpy as np
from tkinter import Tk, Label, Entry, Button, messagebox

# تابع برای ذخیره اطلاعات در فایل
def save_to_file(name, details):
    with open("h.txt", "a") as file:
        file.write(f"{name}: {details}\n")

# تابع برای بارگیری اطلاعات از فایل
def load_from_file():
    if not os.path.exists("h.txt"):
        return {}
    
    known_faces = {}
    with open("h.txt", "r") as file:
        for line in file:
            name, details = line.strip().split(": ", 1)
            known_faces[name] = details
    return known_faces

# تابع برای ذخیره تصویر چهره
def save_face_image(name, face_image):
    if not os.path.exists("faces"):
        os.makedirs("faces")
    cv2.imwrite(f"faces/{name}.jpg", face_image)

# تابع برای بارگیری تصاویر چهره‌ها
def load_face_images():
    known_faces = {}
    labels = []
    faces = []
    label_map = {}

    if not os.path.exists("faces"):
        return known_faces, faces, labels, label_map
    
    for i, filename in enumerate(os.listdir("faces")):
        if filename.endswith(".jpg"):
            name = os.path.splitext(filename)[0]
            image = cv2.imread(os.path.join("faces", filename), cv2.IMREAD_GRAYSCALE)
            known_faces[name] = image
            faces.append(image)
            labels.append(i)
            label_map[i] = name

    return known_faces, faces, labels, label_map

# تابع برای ایجاد پنجره پرسش نام و مشخصات
def ask_for_details():
    def save_details():
        nonlocal name, details
        name = name_entry.get()
        details = details_entry.get()
        if name and details:
            root.quit()
            root.destroy()
        else:
            messagebox.showwarning("خطا", "لطفاً نام و مشخصات را وارد کنید.")

    name, details = None, None
    root = Tk()
    root.title("اطلاعات جدید")
    root.geometry("300x150")

    Label(root, text="نام فرد:").pack()
    name_entry = Entry(root)
    name_entry.pack()

    Label(root, text="مشخصات فرد:").pack()
    details_entry = Entry(root)
    details_entry.pack()

    Button(root, text="ذخیره", command=save_details).pack()

    root.mainloop()

    return name, details

# بارگیری مدل Haar Cascade برای تشخیص چهره
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# بارگیری داده‌های قبلی
known_faces, face_samples, face_labels, label_map = load_face_images()

# ایجاد مدل شناسایی چهره LBPH
recognizer = cv2.face.LBPHFaceRecognizer_create()

# آموزش مدل با داده‌های قبلی
if len(face_samples) > 0:
    recognizer.train(face_samples, np.array(face_labels))

# شروع دوربین
video_capture = cv2.VideoCapture(0)

while True:
    ret, frame = video_capture.read()
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)  # تبدیل فریم به خاکستری
    faces = face_cascade.detectMultiScale(gray_frame, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    for (x, y, w, h) in faces:
        face_roi = gray_frame[y:y+h, x:x+w]  # ناحیه چهره

        # بررسی اینکه آیا داده‌ای برای شناسایی وجود دارد
        if len(face_samples) > 0:
            resized_face = cv2.resize(face_roi, (face_samples[0].shape[1], face_samples[0].shape[0]))

            label, confidence = recognizer.predict(resized_face)

            if confidence < 70:  # مقدار اعتماد کمتر یعنی تشخیص بهتر
                name = label_map.get(label, "Unknown")
            else:
                name = "Unknown"
        else:
            name = "Unknown"

        if name == "Unknown":
            name, details = ask_for_details()
            if name and details:
                known_faces[name] = face_roi
                save_to_file(name, details)
                save_face_image(name, face_roi)

                # اضافه کردن چهره جدید به مدل
                face_samples.append(face_roi)
                face_labels.append(len(label_map))
                label_map[len(label_map)] = name

                # بازآموزی مدل با داده‌های جدید
                recognizer.train(face_samples, np.array(face_labels))

        # نمایش نام روی فریم
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, name, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    # نمایش فریم
    cv2.imshow('Video', frame)

    # خروج با فشار دادن کلید 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# آزاد کردن منابع
video_capture.release()
cv2.destroyAllWindows()
