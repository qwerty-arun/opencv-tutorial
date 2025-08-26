import cv2 as cv
import random

img = cv.imread('assets/light.png', -1)
print(img)
print(type(img))
print(img.shape)

# OpenCV uses BGRA (Blue, Green, Red, Alpha for transparency), whereas standard is RGB

# Access pixel values
# print(img[0])
# print(img[257][45:500])

for i in range(100):
    for j in range(img.shape[1]):
        img[i][j] = [random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)]

cv.imshow('Image', img)
cv.waitKey(0)
cv.destroyAllWindows()