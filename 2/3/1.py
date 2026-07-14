import cv2

# Load the cascade
face_cascade = cv2.CascadeClassifier('cv2_and_xml/haarcascade_frontalface_default.xml')

# To capture video from webcam
cap = cv2.VideoCapture(0)

while True:
    # Read the frame
    _, img = cap.read()

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Detect the faces
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)

    # Print "hello" on the image when faces are detected
    for (x, y, w, h) in faces:
        cv2.putText(img, "hello", (x+80,y-50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2, cv2.LINE_AA)
        #center_x = x + w // 2
        #center_y = y + h // 2
        #radius = int(min(w, h) / 2)
        #cv2.circle(img, (center_x, center_y), radius, (255, 0, 0), 2)

    # Display the image
    cv2.imshow('img', img)

    # Stop if "q" key is pressed
    k = cv2.waitKey(30) & 0xff
    if k == ord('q'):
        break

# Release the VideoCapture object
cap.release()
cv2.destroyAllWindows()
