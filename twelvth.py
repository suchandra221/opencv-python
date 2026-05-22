import cv2
import numpy as np

im = cv2.imread(r'C:\Users\KIIT\Downloads\test.jpg', cv2.IMREAD_GRAYSCALE)

detector = cv2.SimpleBlobDetector_create()

keypoints = detector.detect(im)

im_with_keypoints = cv2.drawKeypoints(
    im,
    keypoints,
    np.array([]),
    (0, 0, 255),
    cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS
)

cv2.imshow("Keypoints", im_with_keypoints)

cv2.waitKey(0)

cv2.destroyAllWindows()