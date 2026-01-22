import cv2
import numpy as np

IMAGE_PATH = './images/sample2.jpg' 

original_color = cv2.imread(IMAGE_PATH)
if original_color is None:
    raise FileNotFoundError(f"Error: Could not load image at {IMAGE_PATH}")
    
original_gray = cv2.cvtColor(original_color, cv2.COLOR_BGR2GRAY)

# 흑백 이미지에서 흰색(255)이 전경(Foreground) 객체가 됩니다.
binary_image = cv2.threshold(original_gray, 127, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)


kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)) 
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (10, 10))
# 침식
erosion_result = cv2.erode(original_gray, kernel, iterations=2)

# 팽창 
dilation_result = cv2.dilate(original_gray, kernel, iterations=2)


cv2.imshow('1. Original', original_gray)


cv2.imshow('2. Erosion ', erosion_result)


cv2.imshow('3. Dilation', dilation_result)

cv2.waitKey(0)
cv2.destroyAllWindows()