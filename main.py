import cv2

image_path = 'cat JPEG'
image = cv2.imread(image_path)
cv2.imshow('cat',image)
cv2.waitKey()