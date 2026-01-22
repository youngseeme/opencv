"""
1)이미지선택
1단계: 이미지 로드이미지 선택: 얼굴 사진, 복잡한 배경이 있는 풍경 사진,
또는 작은 글씨가 있는 사진 등 디테일(세부 묘사)이 많은 이미지 하나를 선택하여

2)그레이스케일 변환: 이미지를 흑백(그레이스케일)으로 변환합니다.

3) 세 가지 블러 적용 및 비교원본 이미지에 다음 세 가지 표준 블러링 기법을 각각 적용
모든 블러에 동일한 커널 크기 (예: 5 by 5)를 사용
cv2.blur(), cv2.GaussianBlur(), cv2.medianBlur()

4) 원본 이미지와 세 가지 블러 처리된 결과를 한 화면에 나란히 출력하여 비교합니다.
힌트: cv2.hconcat() 또는 np.hstack()을 사용하여 이미지를 가로로 합칠 수 있습니다.
"""

import cv2
import numpy as np

file_path = './images/landing.jpg' 
img = cv2.imread(file_path)

if img is None:
    print("이미지 로드 실패")
    exit()

# 그레이스케일로 변환
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
img_copy = img.copy() # 윤곽선을 그릴 원본 복사본


# 평균 필터 (averaging blur)
img_avg = cv2.blur(img, (5, 5)) 

# 가우시안 블러 (노이즈 제거)
# 5x5 커널, sigmaX=0 (자동 계산)
img_gaussian = cv2.GaussianBlur(img, (5, 5), 0)

#본래의 정보와는 전혀 상관없는 밝거나 어두운 점들이 무작위로 흩뿌려진 것처럼 보입니다.
# 미디언 블러 (소금-후추 노이즈에 효과적)
# 5x5 커널 (홀수)
img_median = cv2.medianBlur(img, 5)



# 결과 출력 및 비교 
cv2.putText(img, "Original", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 2)
cv2.putText(img_avg, "Averaging Blurred", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 2)
cv2.putText(img_gaussian, "Gaussian Blurred", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 2)
cv2.putText(img_median, "Median Blurred", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 2)


# 원본, 블러, 모자이크 이미지를 수평으로 합쳐서 비교
img_final = np.hstack([img, img_avg, img_gaussian, img_median])



# 4. 결과 이미지 표시
cv2.imshow('Comparison of landing iamge', img_final)

# 이미지 저장
cv2.imwrite('Comparison of landing image.jpg', img_final)
print(f"이미지 저장 완료")

cv2.waitKey(0)
cv2.destroyAllWindows()