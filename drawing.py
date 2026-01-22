import cv2
import numpy as np

# 1. 전역 변수 설정
drawing = False      # True면 마우스가 눌린 상태 (드래그 중)
ix, iy = -1, -1      # 도형의 시작점 좌표
# img는 메인 루프 밖에서 초기화 (모든 것을 지울 때 사용하기 위해)
img = np.zeros((500, 500, 3), np.uint8) # 500x500 검은색 배경

# --- 상수 정의 ---
COLOR_BLUE = (255, 0, 0)
COLOR_RED = (0, 0, 255)
COLOR_BLACK = (0, 0, 0)

# 2. 마우스 이벤트 콜백 함수 정의
def draw_shape(event, x, y, flags, param):
    global ix, iy, drawing, img
    
    # 마우스 왼쪽 버튼 눌림 (원 그리기 시작)
    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        ix, iy = x, y  #중심값 저장 
        
    # 마우스 오른쪽 버튼 눌림 (선 그리기 시작)
    elif event == cv2.EVENT_RBUTTONDOWN:
        drawing = True
        ix, iy = x, y
        
    # 마우스 이동 중 (실시간 미리보기)
    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing == True:
            # 원본 이미지의 복사본을 만들어 실시간으로 그리기
            img_temp = img.copy() 
            
            # 왼쪽 버튼이 눌린 상태 (원의 미리보기)
            if flags & cv2.EVENT_FLAG_LBUTTON:
                # 반지름 계산: 시작점과 현재 마우스 위치 사이의 유클리드 거리
                r = int(np.sqrt(np.power(x - ix, 2) + np.power(y - iy, 2)))
                # 빨간색 (0, 0, 255) 외곽선으로 원 미리보기
                cv2.circle(img_temp, (ix, iy), r, COLOR_RED, 2) 
            
            # 오른쪽 버튼이 눌린 상태 (선의 미리보기)
            elif flags & cv2.EVENT_FLAG_RBUTTON:
                # 초록색 (0, 255, 0) 선 미리보기
                cv2.line(img_temp, (ix, iy), (x, y), (0, 255, 0), 2) 

            cv2.imshow('Drawing Canvas', img_temp) # 임시 이미지를 화면에 표시
            
    # 마우스 왼쪽 버튼 놓임 (원 완성)
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        r = int(np.sqrt(np.power(x - ix, 2) + np.power(y - iy, 2)))
        # 최종 원을 원본 이미지에 영구적으로 파란색 채우기로 그리기
        cv2.circle(img, (ix, iy), r, COLOR_BLUE, -1) 
        cv2.imshow('Drawing Canvas', img)

    # 마우스 오른쪽 버튼 놓임 (선 완성)
    elif event == cv2.EVENT_RBUTTONUP:
        drawing = False
        # 최종 선을 원본 이미지에 영구적으로 빨간색 굵은 선으로 그리기
        cv2.line(img, (ix, iy), (x, y), COLOR_RED, 5) 
        cv2.imshow('Drawing Canvas', img)


# 3. 메인 루프 설정
cv2.namedWindow('Drawing Canvas') 
cv2.setMouseCallback('Drawing Canvas', draw_shape)

print("--- 프로그램 안내 ---")
print("1. 마우스 왼쪽 버튼 드래그: 파란색 원 그리기")
print("2. 마우스 오른쪽 버튼 드래그: 빨간색 선 그리기")
print("3. 'c' 키: 캔버스 초기화")
print("4. 'q' 키: 프로그램 종료")
print("--------------------")

# 4. 이미지 표시 및 키보드 이벤트 처리 루프
while(1):
    cv2.imshow('Drawing Canvas', img)
    # 1ms 대기하며 키 입력 감지
    key = cv2.waitKey(1) & 0xFF 
    
    # 'q' 키를 누르면 종료
    if key == ord('q'): # ord : 문자의 유니코드값을 줌 <=> chr : 유니코드를 문자로 값을 주는 함수
        break
    
    # 'c' 키를 누르면 캔버스 초기화 (검은색으로 채움)
    elif key == ord('c'):
        img = np.zeros((500, 500, 3), np.uint8)
        cv2.imshow('Drawing Canvas', img)

cv2.destroyAllWindows()