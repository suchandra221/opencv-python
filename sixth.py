import cv2

img = cv2.imread(r'C:\Users\KIIT\Downloads\test.jpg')

imageCircle = img.copy()

circle_center = (415, 190)

radius = 100

cv2.circle(imageCircle, circle_center, radius, (0, 0, 255), thickness=3, lineType=cv2.LINE_AA)

cv2.imshow("Image Circle", imageCircle)

cv2.waitKey(0)

cv2.destroyAllWindows()