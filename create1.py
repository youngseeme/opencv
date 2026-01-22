import cv2
import numpy as np

# --- 1. 하늘색 배경 이미지 생성 (500x500) ---
SIZE = 500
# 하늘색 (Blue, Green, Red 순서: BGR)
# B=255, G=200, R=100 (밝은 하늘색 계열)
SKY_BLUE = [255, 200, 100] 

# 500x500 크기의 3채널(컬러) 이미지 생성
img = np.full((SIZE, SIZE, 3), SKY_BLUE, dtype=np.uint8) 

# 이미지 너비와 높이
img_h, img_w, _ = img.shape 

# --- 2. 텍스트 표시 설정 ---
text = "OpenCV Text Practice"
font = cv2.FONT_HERSHEY_TRIPLEX  # 요청된 폰트
font_scale = 1.2
thickness = 2
color = (0, 0, 255)              # 빨간색 (BGR 순서: B=0, G=0, R=255)

# --- 3. 텍스트 크기 계산 및 위치 조정 ---

# 텍스트의 크기를 측정합니다.
# `baseline`은 텍스트 아래에 그려지는 선의 높이입니다.
(text_w, text_h), baseline = cv2.getTextSize(text, font, font_scale, thickness)

# 텍스트를 상단 중앙에 배치할 좌표 계산
# x 좌표: (이미지 너비 - 텍스트 너비) / 2
center_x = (img_w - text_w) // 2

# y 좌표: 상단에서 약간의 여백을 둡니다 (예: 텍스트 높이 + 10 픽셀)
# 텍스트를 그릴 때 y 좌표는 텍스트의 아래쪽 기준선(baseline) 위치입니다.
padding = 20
center_y = text_h + padding

# --- 4. 이미지에 텍스트 그리기 ---
# cv2.putText(이미지, 텍스트, 시작 좌표(x, y), 폰트, 크기, 색상, 두께)
cv2.putText(img, 
            text, 
            (center_x, center_y), 
            font, 
            font_scale, 
            color, 
            thickness)

# --- 5. 결과 이미지 표시 ---
cv2.imshow('Sky Blue Background with OpenCV Text', img)
cv2.waitKey(0)
cv2.destroyAllWindows()