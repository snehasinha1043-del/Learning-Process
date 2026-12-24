import cv2
import numpy as np

canvas = np.zeros((480, 640, 3), dtype=np.uint8) #creates a blank black image from scratch.

#Syntax :- 
#cv2.line(image, start, end, color, thickness)
cv2.line(canvas, (100, 100), (400, 300), (255, 0, 0), 5) #draws directly onto your canvas array by modifying the pixel values

cv2.imshow("Drawing Canvas", canvas)

cv2.waitKey(0)
cv2.destroyAllWindows()

