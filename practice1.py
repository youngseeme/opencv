import cv2
import numpy as np
import os # 파일 존재 확인용 # os 명령어를 사용할 수 있게

# ==================================================
# 과제 1번 
# 500*500, 하늘색 배경 이미지 , 넘파이 배열 생성
# 이미지 상단 중앙에 cv2.FONT_HERSHEY_TRIPLEX 폰트, 빨강색
# test : "OpenCV Text Practice"
# 내가 원하는 하늘색 RGB :212 240 240 -> BGR : 240 240 212
# 내가 원하는 빨강색 RGB : 255 150 138 -> 138 150 255
img_skyblue = np.full((500, 500, 3), (240, 240, 212), dtype=np.uint8) # 이미지 생성
cv2.putText(img_skyblue, "OpenCV Text Practice", (60, 50), # x, y 좌표값
            cv2.FONT_HERSHEY_TRIPLEX, 1, # 폰트, 크기
            (138, 150, 255), 3) # 색정보, 두께
file_name_out = 'skyblue_red_practice.jpg'

# 이미지 표시
# 'Practice Image'라는 이름의 창에 원본 이미지를 표시합니다.
cv2.imshow('Practice Image', img_skyblue) 

# 키 입력 대기
# '0'은 키 입력이 있을 때까지 무한정 대기하라는 의미입니다.
cv2.waitKey(0)

# 이미지 저장
cv2.imwrite(file_name_out, img_skyblue)
print(f"과제 이미지 저장 완료: {file_name_out}")

# 모든 창 닫기
cv2.destroyAllWindows()


# ================================
# 과제 2번
# 임의 이미지 출력 후, 이미지 소개글 화면 하단에 출력
# opencv 영어만 가능, 한글 원할경우 pilow 모듈 사용

# 사용할 이미지 파일 경로 설정
file_path = './sea_of_love.jpg' 

# 파일 못찾을 경우 에러 방지
if not os.path.exists(file_path): # os명령어로 경로 설정
    # (not) 이 경로가 없으면 True, 있으면 False
    print(f"오류: '{file_path}' 파일을 찾을 수 없습니다. 경로를 확인해주세요.")
    # 임의의 검은색 이미지 생성 (파일이 없을 경우)
    #np.zeros - 매개변수가 tuple여야 한다. 300 by 400 by 3 크기의 이미지를 만들고 값을 0으로 초기화 한다 
    #색상은 검정이 된다 값이 0으로 구성되어 있으므로
    # 컴퓨터 R, G, B 각각 한바이트
    # r: 이진수 00000000~11111111 -> 십진수로 0~255 까지 0: 빛X, 255: 가장 강한 빨강빛
    # 검정색은 R=0, G=0, B=0, 화이트는 R=255, G=255, B=255
    img_color = np.zeros((300, 400, 3), dtype=np.uint8) # 이미지 생성
    cv2.putText(img_color, "No Image Found", (50, 150), # x, y 좌표값
                cv2.FONT_HERSHEY_SIMPLEX, 1, # 폰트, 크기
                (255, 255, 255), 2) # 색정보, 두께
    file_name_out = 'output_no_file.jpg'
else:
    # 2. 이미지 읽기 (컬러: 기본값)
    # 이미지 파일이 NumPy 배열로 로드됩니다.
    img_wiz = cv2.imread(file_path)
    print(type (img_wiz)) #타입도 확인 - ndarray 임 
    print(f"원본 이미지 shape: {img_wiz.shape}")
    resized_wiz = cv2.resize(img_wiz, (1000, 600))
    h, w, c = resized_wiz.shape
    
    t1 = 'These are two players from the KT Wiz,'
    t2 = 'and they recreated the Sea of Love music video just for the fans.' 
    t3 = 'The player on the left, Yoon Jun-hyuk, unfortunately moved to another team.'
    t4 = 'The player on the right, Ahn Hyun-min, is my absolute favorite.'
    t5 = 'He is very own gorilla of KT, the legendary Kerilla!'
    text = [t1, t2, t3, t4, t5]

    padding = 130
    canvas = np.full((h + padding, w, 3), (0, 0, 0), dtype=np.uint8)
    canvas[0:h, 0:w] = resized_wiz

    for i in range(5):
        text_position = (10, h+10+(i+1)*20)
        cv2.putText(canvas, text[i], text_position,
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    file_name_out = 'ktwiz.jpg'


    # 이미지 표시 
    # 'Practice Image'라는 이름의 창에 원본 이미지를 표시합니다.
    cv2.imshow('Practice Image', canvas) 

    # 키 입력 대기
    # '0'은 키 입력이 있을 때까지 무한정 대기하라는 의미입니다.
    cv2.waitKey(0)

    # 이미지 저장
    cv2.imwrite(file_name_out, canvas)
    print(f"과제 이미지 저장 완료: {file_name_out}")

    # 모든 창 닫기
    cv2.destroyAllWindows()

