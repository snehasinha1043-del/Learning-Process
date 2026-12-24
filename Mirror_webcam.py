import cv2

cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1) #horizontal

    cv2.imshow("Mirror Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):  #pauses 1ms
        break

cap.release()
cv2.destroyAllWindows()
