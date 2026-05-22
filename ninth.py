import cv2
import numpy as np

image = cv2.imread(r'C:\Users\KIIT\Downloads\test.jpg')

if image is None:
    print('Could not read image')
else:
    kernel1 = np.array([[0, 0, 0],
                        [0, 1, 0],
                        [0, 0, 0]])

    identity = cv2.filter2D(src=image, ddepth=-1, kernel=kernel1)

    cv2.imshow('Original', image)
    cv2.imshow('Identity', identity)

    cv2.waitKey(0)
    cv2.imwrite('identity.jpg', identity)
    cv2.destroyAllWindows()

    kernel2 = np.ones((5, 5), np.float32) / 25

    blur = cv2.filter2D(src=image, ddepth=-1, kernel=kernel2)

    cv2.imshow('Original', image)
    cv2.imshow('Kernel Blur', blur)

    cv2.waitKey(0)
    cv2.imwrite('blur_kernel.jpg', blur)
    cv2.destroyAllWindows()