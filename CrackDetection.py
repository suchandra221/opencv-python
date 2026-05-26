import cv2
import numpy as np

image = cv2.imread("test.jpg")

if image is None:
    print("Image not found. Check image name and path.")
    exit()

image = cv2.resize(image, (700, 500))

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)

edges = cv2.Canny(blur, 50, 150)

kernel = np.ones((3, 3), np.uint8)
dilated = cv2.dilate(edges, kernel, iterations=1)

contours, hierarchy = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

output = image.copy()
crack_count = 0

for contour in contours:
    area = cv2.contourArea(contour)

    if area > 50:
        crack_count = crack_count + 1
        x, y, w, h = cv2.boundingRect(contour)

        cv2.rectangle(output, (x, y), (x + w, y + h), (0, 0, 255), 2)
        cv2.drawContours(output, [contour], -1, (0, 255, 0), 1)

print("Total crack-like regions detected:", crack_count)

cv2.imshow("Original Image", image)
cv2.imshow("Edges", edges)
cv2.imshow("Crack Detection Output", output)

cv2.waitKey(0)
cv2.destroyAllWindows()