import cv2 as cv

# -1, cv.IMREAD_COLOR : Loads a color image. Any transparency of image will be neglected. It is the default flag

# 0, cv.IMREAD_GRAYSCALE : Loads image in grayscale mode

# 1, cv.IMREAD_UNCHANGED : Loads image as such including alpha channel

img = cv.imread('assets/light.png', 0)

# Resizing an image
# img = cv.resize(img, (400,400))
img = cv.resize(img, (0,0), fx=0.5, fy=0.5)

# Rotate an image
img = cv.rotate(img, cv.ROTATE_90_COUNTERCLOCKWISE)

# Save the image
cv.imwrite('new_img.png', img)

# Display the image
cv.imshow('Image', img)
cv.waitKey(0) # wait infinite amount of time, '5' will mean wait for 5 secs, for a key to be pressed
cv.destroyAllWindows()