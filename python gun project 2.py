import numpy as np
import imutils
import cv2
import datetime

# Load the Haar cascade classifier (use correct path)
gun_cascade = cv2.CascadeClassifier(r'C:\Users\Prathmesh\Desktop\ALL Softwares\python_cascade.xml')

# Start the camera
camera = cv2.VideoCapture(0)
if not camera.isOpened():
    print("Error: Unable to open video source.")
    exit()

# Main loop
while True:
    ret, frame = camera.read()
    if not ret:
        print("Error: Unable to read frame.")
        break

    # Resize frame for faster processing
    frame = imutils.resize(frame, width=500)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect guns
    guns = gun_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5,
        minSize=(100, 100)
    )

    # Draw rectangles around detected guns
    for (x, y, w, h) in guns:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)

    # Show result
    cv2.imshow("Security Feed - Press 'q' to Quit", frame)

    # Check for key press to exit
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        print("Exiting...")
        break

# Cleanup
camera.release()
cv2.destroyAllWindows()