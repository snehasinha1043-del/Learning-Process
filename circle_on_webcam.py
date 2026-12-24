import cv2

cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

   #cv2.circle(image, center, radius, color, thickness)
    cv2.circle(frame, (200, 200), 20, (0, 255, 0), -1)  #color - Green (0, 255, 0) 

    cv2.imshow("Circle", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

"""
Red (0, 0, 255)
Green (0, 255, 0)
Blue (255, 0, 0)
White (255, 255, 255)
Yellow (0, 255, 255)
Black (0, 0, 0)
"""
