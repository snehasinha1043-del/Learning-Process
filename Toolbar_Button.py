import cv2

cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()

    if not success:
        break

    cv2.rectangle(frame, (50, 50), (300, 150), (255, 0, 0), 3) #puts rectangular border

    cv2.putText(frame, "AirDraw", (70, 110), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2) #Adds text - AirDraw with font style 'hershey' of color green.

    cv2.imshow("Drawing", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

#useful for selecting buttons and toolbar. 
