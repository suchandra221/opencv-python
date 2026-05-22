import cv2
import numpy as np

bright = cv2.imread(r'C:\Users\KIIT\Downloads\test.jpg')

bgr = [40, 158, 16]
thresh = 40

minBGR = np.array([bgr[0] - thresh, bgr[1] - thresh, bgr[2] - thresh])
maxBGR = np.array([bgr[0] + thresh, bgr[1] + thresh, bgr[2] + thresh])

maskBGR = cv2.inRange(bright, minBGR, maxBGR)
resultBGR = cv2.bitwise_and(bright, bright, mask=maskBGR)

hsv = cv2.cvtColor(np.uint8([[bgr]]), cv2.COLOR_BGR2HSV)[0][0]

minHSV = np.array([hsv[0] - thresh, hsv[1] - thresh, hsv[2] - thresh])
maxHSV = np.array([hsv[0] + thresh, hsv[1] + thresh, hsv[2] + thresh])

brightHSV = cv2.cvtColor(bright, cv2.COLOR_BGR2HSV)
maskHSV = cv2.inRange(brightHSV, minHSV, maxHSV)
resultHSV = cv2.bitwise_and(bright, bright, mask=maskHSV)

cv2.imshow("Result BGR", resultBGR)
cv2.imshow("Result HSV", resultHSV)

cv2.waitKey(0)
cv2.destroyAllWindows()