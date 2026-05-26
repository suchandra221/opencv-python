import cv2
import numpy as np

image = cv2.imread("test.jpg")

if image is None:
    print("Image not found. Check image name and path.")
    exit()

image = cv2.resize(image, (700, 500))

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)

_, threshold = cv2.threshold(blur, 100, 255, cv2.THRESH_BINARY)

contours, hierarchy = cv2.findContours(threshold, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

output = image.copy()

for contour in contours:
    area = cv2.contourArea(contour)

    if area > 500:
        perimeter = cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, 0.02 * perimeter, True)

        x, y, w, h = cv2.boundingRect(approx)

        sides = len(approx)

        if sides == 3:
            shape_name = "Triangle"
        elif sides == 4:
            shape_name = "Rectangle or Square"
        elif sides > 4:
            shape_name = "Circle or Oval"
        else:
            shape_name = "Unknown"

        cv2.drawContours(output, [approx], -1, (0, 255, 0), 2)
        cv2.rectangle(output, (x, y), (x + w, y + h), (255, 0, 0), 2)

        text = shape_name + " W:" + str(w) + " H:" + str(h)

        cv2.putText(
            output,
            text,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 0, 255),
            2
        )

cv2.imshow("Shape Boundary Analyzer Output", output)

cv2.waitKey(0)
cv2.destroyAllWindows()