"""
이미지를 읽어서 소개글 쓰기 
한글표시 , OpenCV의 기본 cv2.putText()는 한글을 지원하지 않으므로, 
Pillow (PIL) 라이브러리의 ImageFont와 ImageDraw를 사용하여 "안녕하세요"라는 한글 텍스트를 표시하는 
대체 방법을 구현하고, 결과를 OpenCV 창에 띄우세요.
"""

import os 
import cv2
import numpy as np
from PIL import ImageFont, ImageDraw, Image # Pillow 라이브러리
from PIL import Image as PILImage # 충돌 방지

# --- 1. 흰색 배경 이미지 생성 (500x500) ---
#흰색은 255임 모두 1로 채워줘야 함 
# SIZE = 800
# # 255로 채워진 500x500, 3채널(컬러) 이미지 생성
# img = np.ones((SIZE, SIZE, 3), dtype=np.uint8) * 255 

# #노란색 배경으로 채우려면 
# yellow_color = [0, 255, 255]
# img = np.full((SIZE, SIZE, 3), yellow_color, dtype=np.uint8)
print("****************")
file_path = './images/sample2.jpg' # 실제 이미지 파일 경로로 변경하세요.
print("****************")
# 이미지 파일이 없으면 오류 메시지 출력 후 종료
if not os.path.exists(file_path):
    print(f"오류: '{file_path}' 파일을 찾을 수 없습니다. ")
    print("예시: sample_image.jpg 파일을 './images/' 폴더에 넣어주세요.")
    exit()

# 이미지 로드
img = cv2.imread(file_path)

# 이미지 로드 실패 시
if img is None:
    print(f"오류: '{file_path}' 이미지를 로드할 수 없습니다. 파일 손상 여부를 확인하세요.")
    exit()

SIZE2, SIZE1, c = img.shape

# --- 3. 한글 표시 (Pillow 사용) ---
# OpenCV는 한글을 직접 지원하지 않으므로 PIL을 사용합니다.
# pip install pillow 
# OpenCV 이미지를 PIL 이미지로 변환 (BGR -> RGB 변환 필수)
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img_pil = PILImage.fromarray(img_rgb)

#Pillow 이미지 객체(img_pil)를 인수로 받아, 그 이미지에 그리기 작업(텍스트, 선, 도형 등)을 수행할 수 있는 "붓"이나 "연필"과 
#같은 드로잉 객체(draw)를 생성합니다

draw = ImageDraw.Draw(img_pil) #도화지 가져오기, 그림을 그리려면 도화지 컨텍스트가 있어야 한다 

# 3-2. 폰트 로드 (시스템에 설치된 폰트 경로로 변경해야 함)
# 아래 경로는 예시입니다. 사용자의 환경에 맞게 변경하세요.
try:
    font_path = "C:/Windows/Fonts/NanumGothicBold.ttf" # Windows 예시
    if not os.path.exists(font_path):
        # Linux/macOS 예시: 
        font_path = "/usr/share/fonts/truetype/nanum/NanumGothic.ttf" 
    
    font = ImageFont.truetype(font_path, 20)
except IOError:
    print("\n경고: 한글 폰트 파일을 찾을 수 없습니다. 한글 표시를 건너뜜.")
    font = None


if not font:
    print("폰트를 지원하지 않습니다")
    exit() # 프로그램 종료


#한글 텍스트 그리기
korean_text =["이 그림은 풍경화입니다. ", "이 그림을 보고 있으면 마음이 평화로워집니다."]

#y축 대강 측정하기 # 줄간격 위해서 글자 높이 구하기
bbox = draw.textbbox((0, 0), "한글", font=font) 
text_h = bbox[3] - bbox[1] #문장 출력에 필요한 높이 
y_pos = SIZE2 - len(korean_text) * text_h - 100# 시작위치 지정 
# 하단을 기준으로! 글자 추가돼도 하단기준은 변하지 않게

print(y_pos)
for text in korean_text:
    # 텍스트를 그릴 위치 (이미지 중앙 하단)  textsize에서 버전 바뀜    
    draw.text((10, y_pos), text, font=font, fill=(255, 255, 255)) # PIL은 RGB 순서 (초록색 계열)
    y_pos += 50
# PIL 이미지를 다시 OpenCV 형식으로 변환 (RGB -> BGR 변환 필수)
img_final = cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)

# --- 결과 이미지 표시 ---
cv2.imshow('homework2', img_final)
cv2.waitKey(0)
cv2.destroyAllWindows()

