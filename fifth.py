import cv2

img = cv2.imread(r'C:\Users\KIIT\Downloads\test.jpg')

cv2.imshow('Original Image', img)
cv2.waitKey(0)

if img is None:
    print('Could not read image')

imageLine = img.copy()

pointA = (200, 80)
pointB = (450, 80)

cv2.line(imageLine, pointA, pointB, (255, 255, 0), thickness=3, lineType=cv2.LINE_AA)

cv2.imshow('Image Line', imageLine)

cv2.waitKey(0)

cv2.destroyAllWindows()