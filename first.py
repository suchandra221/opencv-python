import cv2

img_grayscale = cv2.imread(r'C:\Users\KIIT\Downloads\test.jpg', 0)

cv2.imshow('grayscale image', img_grayscale)

cv2.waitKey(0)

cv2.destroyAllWindows()

cv2.imwrite('grayscale.jpg', img_grayscale)