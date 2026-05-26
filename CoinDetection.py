import cv2
import numpy as np

image = cv2.imread("test.jpg")

if image is None:
    print("Image not found. Check image name and path.")
    exit()

image = cv2.resize(image, (700, 500))

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (9, 9), 2)

circles = cv2.HoughCircles(
    blur,
    cv2.HOUGH_GRADIENT,
    dp=1.2,
    minDist=50,
    param1=100,
    param2=30,
    minRadius=20,
    maxRadius=80
)

output = image.copy()
coin_count = 0

if circles is not None:
    circles = np.uint16(np.around(circles))

    for circle in circles[0, :]:
        x, y, radius = circle
        coin_count = coin_count + 1

        cv2.circle(output, (x, y), radius, (0, 255, 0), 3)
        cv2.circle(output, (x, y), 2, (0, 0, 255), 3)

cv2.putText(
    output,
    "Coins Count: " + str(coin_count),
    (30, 40),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (255, 0, 0),
    2
)

print("Total coins detected:", coin_count)

cv2.imshow("Coin Detection Output", output)

cv2.waitKey(0)
cv2.destroyAllWindows()