import cv2
import numpy as np

def region_of_interest(image):
    height = image.shape[0]
    width = image.shape[1]

    polygon = np.array([[
        (100, height),
        (width - 100, height),
        (width // 2, height // 2)
    ]])

    mask = np.zeros_like(image)
    cv2.fillPoly(mask, polygon, 255)

    masked_image = cv2.bitwise_and(image, mask)
    return masked_image

def draw_lines(image, lines):
    line_image = np.zeros_like(image)

    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]
            cv2.line(line_image, (x1, y1), (x2, y2), (0, 255, 0), 5)

    final_image = cv2.addWeighted(image, 0.8, line_image, 1, 1)
    return final_image

video = cv2.VideoCapture("road.mp4")

if not video.isOpened():
    print("Video not found. Check video name and path.")
    exit()

while True:
    ret, frame = video.read()

    if ret == False:
        break

    frame = cv2.resize(frame, (800, 500))

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blur, 50, 150)

    roi = region_of_interest(edges)

    lines = cv2.HoughLinesP(
        roi,
        2,
        np.pi / 180,
        100,
        minLineLength=40,
        maxLineGap=5
    )

    result = draw_lines(frame, lines)

    cv2.imshow("Lane Detection", result)

    if cv2.waitKey(25) & 0xFF == ord("q"):
        break

video.release()
cv2.destroyAllWindows()